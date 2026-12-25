"""Offline regression checks: no credentials or network required."""
import argparse
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("github_research", Path(__file__).parents[1] / "github_research.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def options(**kwargs):
    values = dict(cache_dir=None, refresh=False, timeout=2, max_requests=60)
    return argparse.Namespace(**(values | kwargs))


def repo(number, name):
    return {"id": number, "full_name": name, "html_url": "https://github.com/" + name}


class Response:
    def __init__(self, data):
        self.data = data

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def read(self, size):
        return json.dumps(self.data).encode()


class ResearchTests(unittest.TestCase):
    def test_search_merges_aliases_and_preserves_incomplete_flag(self):
        class Fake:
            blocked = None

            def get(self, route, params):
                items = [repo(1, "group/renamed"), repo(2, "group/second")] if params["q"] == "first" else [repo(1, "group/old-name")]
                return {"items": items, "total_count": len(items), "incomplete_results": params["q"] == "second"}

        result = module.search(Fake(), argparse.Namespace(query=["first", "second", "first"], pages=1, per_query=3, sort="best-match"))
        self.assertEqual(len(result["repositories"]), 2)
        self.assertEqual(result["repositories"][0]["matched_queries"], ["first", "second"])
        self.assertTrue(result["search_incomplete"])
        self.assertEqual(result["attempted_queries"], 2)

    def test_rate_limit_preserves_results_without_retrying_next_queries(self):
        class Fake:
            blocked = None

            def get(self, route, params):
                if params["q"] == "second":
                    self.blocked = module.FetchError(429, "rate limited", True)
                    raise self.blocked
                return {"items": [repo(1, "group/one")], "total_count": 1}

        result = module.search(Fake(), argparse.Namespace(query=["first", "second", "third"], pages=1, per_query=3, sort="stars"))
        self.assertEqual(len(result["repositories"]), 1)
        self.assertEqual(result["attempted_queries"], 2)
        self.assertEqual(result["errors"][0]["status"], 429)

    def test_inspection_marks_missing_release_and_filters_pull_requests(self):
        class Fake:
            blocked = None

            def get(self, route, params=None):
                if route.endswith("/readme"):
                    return {"encoding": "base64", "content": "aGVsbG8=", "sha": "readme-sha"}
                if route.endswith("/contents"):
                    return [{"name": "LICENSE", "type": "file"}]
                if route.endswith("/releases/latest"):
                    raise module.FetchError(404, "missing")
                if route.endswith("/issues"):
                    return [{"number": 1, "pull_request": {}}, {"number": 2, "title": "actual issue"}]
                return repo(1, "group/one")

        result = module.inspect(Fake(), argparse.Namespace(repo=["group/one"]))
        record = result["repositories"][0]
        self.assertEqual(result["errors"], [])
        self.assertEqual(record["readme"]["text"], "hello")
        self.assertIsNone(record["latest_stable_release"])
        self.assertEqual(record["checks"]["latest_stable_release"], "not_found_or_not_visible")
        self.assertEqual([item["number"] for item in record["open_issue_sample"]], [2])
        self.assertEqual(record["evidence_level"], "metadata_and_documents_only")

    def test_cache_identity_refresh_and_request_budget(self):
        with tempfile.TemporaryDirectory() as directory, patch.dict(module.os.environ, {"GITHUB_TOKEN": "", "GH_TOKEN": ""}):
            client = module.Client(options(cache_dir=directory, max_requests=1))
            with patch.object(client.opener, "open", return_value=Response({"ok": 1})) as request:
                self.assertEqual(client.get("/repos/group/one"), {"ok": 1})
                client.get("/repos/group/one")
                self.assertEqual(request.call_count, 1)
                self.assertEqual(client.hits, 1)
            with self.assertRaises(module.FetchError):
                client.get("/repos/group/two")
            fresh = module.Client(options(cache_dir=directory, refresh=True))
            with patch.object(fresh.opener, "open", return_value=Response({"ok": 2})) as request:
                self.assertEqual(fresh.get("/repos/group/one"), {"ok": 2})
                self.assertEqual(request.call_count, 1)
            with patch.dict(module.os.environ, {"GITHUB_TOKEN": "test-identity-token"}):
                private = module.Client(options(cache_dir=directory))
                with patch.object(private.opener, "open", return_value=Response({"ok": 3})) as request:
                    private.get("/repos/group/one")
                    self.assertEqual(request.call_count, 1)
            for item in Path(directory).iterdir():
                self.assertNotIn("test-identity-token", item.read_text())

    def test_repo_input_and_credential_redirect(self):
        self.assertEqual(module.normalize_repo("https://github.com/group/project.git"), "group/project")
        for value in ("https://github.com.evil.test/group/repo", "https://user:pass@github.com/group/repo", "group/../repo", "https://github.com/group/repo/tree/main"):
            with self.assertRaises(argparse.ArgumentTypeError):
                module.normalize_repo(value)
        with self.assertRaises(module.FetchError):
            module.GitHubRedirects().redirect_request(None, None, 302, "", {}, "https://other.test/collect")

    def test_existing_output_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "previous.json"
            output.write_text("keep")
            with patch.object(module, "Client") as client, patch.object(module.sys, "stderr"):
                status = module.main(["search", "--query", "anything", "--out", str(output)])
            self.assertEqual(status, 1)
            self.assertEqual(output.read_text(), "keep")
            client.assert_not_called()


if __name__ == "__main__":
    unittest.main()
