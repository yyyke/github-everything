#!/usr/bin/env python3
"""Read-only GitHub research snapshots. Python 3.10+, standard library only."""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

VERSION = "1.1"
API = "https://api.github.com"
REPO = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})/[A-Za-z0-9_.-]{1,100}\Z")


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class FetchError(Exception):
    def __init__(self, status, message, stop=False):
        super().__init__(message)
        self.status, self.stop = status, stop


class GitHubRedirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        parsed = urlsplit(newurl)
        if parsed.scheme != "https" or parsed.hostname != "api.github.com" or parsed.port not in (None, 443):
            raise FetchError(code, "Refused redirect outside GitHub API")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


class Client:
    def __init__(self, args):
        self.token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
        self.cache = Path(args.cache_dir) if args.cache_dir else None
        self.refresh, self.timeout = args.refresh, args.timeout
        self.limit, self.requests, self.hits = args.max_requests, 0, 0
        self.blocked = None
        self.evidence = []
        self.opener = build_opener(GitHubRedirects())

    def get(self, route, params=None):
        url = API + route + ("?" + urlencode(params) if params else "")
        auth_scope = hashlib.sha256(self.token.encode()).hexdigest()[:16]
        key = hashlib.sha256((auth_scope + url).encode()).hexdigest()
        cache_file = self.cache / (key + ".json") if self.cache else None
        if cache_file and not self.refresh:
            try:
                record = json.loads(cache_file.read_text(encoding="utf-8"))
                age = time.time() - record["timestamp"]
                if 0 <= age < 3600 and record["url"] == url:
                    self.hits += 1
                    self.evidence.append({"url": url, "fetched_at": record["fetched_at"], "cached": True})
                    return record["data"]
            except (OSError, ValueError, KeyError, TypeError):
                pass
        if self.blocked:
            raise self.blocked
        headers = {"Accept": "application/vnd.github+json", "User-Agent": "github-everything/" + VERSION,
                   "X-GitHub-Api-Version": "2022-11-28"}
        if self.token:
            headers["Authorization"] = "Bearer " + self.token
        for attempt in range(3):
            if self.requests >= self.limit:
                self.blocked = FetchError(None, "Request budget reached; retain partial results", True)
                raise self.blocked
            self.requests += 1
            try:
                with self.opener.open(Request(url, headers=headers), timeout=self.timeout) as response:
                    raw = response.read(12_000_001)
                if len(raw) > 12_000_000:
                    raise FetchError(None, "API response exceeded 12 MB")
                data = json.loads(raw)
                fetched = now()
                self.evidence.append({"url": url, "fetched_at": fetched, "cached": False})
                if cache_file:
                    record = {"url": url, "timestamp": time.time(), "fetched_at": fetched, "data": data}
                    try:
                        cache_file.parent.mkdir(parents=True, exist_ok=True)
                        temp = cache_file.with_suffix(f".{os.getpid()}.tmp")
                        temp.write_text(json.dumps(record, ensure_ascii=False), encoding="utf-8")
                        temp.replace(cache_file)
                    except OSError:
                        pass  # An optional cache failure does not discard a successful response.
                return data
            except HTTPError as exc:
                limited = exc.code in (403, 429)
                if limited:
                    hint = exc.headers.get("retry-after") or exc.headers.get("x-ratelimit-reset")
                    self.blocked = FetchError(exc.code, "Access/rate limit; retry later" + (f" (server hint: {hint})" if hint else ""), True)
                    raise self.blocked from None
                if exc.code == 401:
                    self.blocked = FetchError(401, "GitHub authentication rejected; token was not logged", True)
                    raise self.blocked from None
                if exc.code >= 500 and attempt < 2:
                    time.sleep(.5 * (attempt + 1))
                    continue
                raise FetchError(exc.code, f"GitHub API returned HTTP {exc.code}") from None
            except (URLError, TimeoutError, OSError) as exc:
                if attempt < 2:
                    time.sleep(.5 * (attempt + 1))
                    continue
                raise FetchError(None, f"Network failure ({type(exc).__name__}); no complete response") from None
            except (ValueError, UnicodeError):
                raise FetchError(None, "GitHub returned invalid JSON") from None


def normalize_repo(value):
    value = value.strip()
    if "://" in value:
        url = urlsplit(value)
        if url.scheme != "https" or url.hostname != "github.com" or url.username or url.password or url.port not in (None, 443):
            raise argparse.ArgumentTypeError("Use owner/repo or an HTTPS github.com repository URL")
        if url.query or url.fragment:
            raise argparse.ArgumentTypeError("Use the repository root URL without query or fragment")
        value = url.path.strip("/")
    value = value.removesuffix(".git")
    if not REPO.fullmatch(value) or value.split("/")[1] in (".", ".."):
        raise argparse.ArgumentTypeError("Invalid repository name; expected owner/repo")
    return value


def summary(repo):
    fields = ("id", "full_name", "html_url", "description", "language", "topics", "stargazers_count",
              "forks_count", "open_issues_count", "created_at", "updated_at", "pushed_at", "archived",
              "disabled", "visibility", "default_branch", "homepage", "fork")
    result = {key: repo.get(key) for key in fields}
    license_ = repo.get("license")
    result["license"] = {key: license_.get(key) for key in ("spdx_id", "name", "url")} if license_ else None
    result["open_issues_count_includes_pull_requests"] = True
    return result


def problem(scope, error):
    return {"scope": scope, "status": error.status, "message": str(error)}


def search(client, args):
    repositories, queries, errors = {}, [], []
    for query in dict.fromkeys(args.query):
        entry = {"query": query, "pages": [], "incomplete_results": False}
        queries.append(entry)
        for page in range(1, args.pages + 1):
            params = {"q": query, "per_page": args.per_query, "page": page}
            if args.sort != "best-match":
                params.update(sort=args.sort, order="desc")
            try:
                data = client.get("/search/repositories", params)
            except FetchError as exc:
                errors.append(problem(query, exc))
                break
            entry["total_count"] = data.get("total_count")
            entry["incomplete_results"] |= bool(data.get("incomplete_results"))
            items = data.get("items", [])
            entry["pages"].append({"page": page, "returned": len(items)})
            for item in items:
                key = item.get("id") or item["full_name"].casefold()
                if key not in repositories:
                    repositories[key] = {**summary(item), "matched_queries": []}
                if query not in repositories[key]["matched_queries"]:
                    repositories[key]["matched_queries"].append(query)
            if len(items) < args.per_query:
                break
        if client.blocked:
            break
    return {"queries": queries, "repositories": list(repositories.values()), "errors": errors,
            "requested_queries": len(set(args.query)), "attempted_queries": len(queries),
            "search_incomplete": any(q["incomplete_results"] for q in queries)}


def inspect(client, args):
    records, errors = [], []
    names = list(dict.fromkeys(repo.casefold() for repo in args.repo))
    for name in names:
        root = "/repos/" + name
        try:
            metadata = client.get(root)
        except FetchError as exc:
            errors.append(problem(name, exc))
            if exc.stop:
                break
            continue
        record = {"repository": summary(metadata), "checks": {}, "evidence_level": "metadata_and_documents_only"}
        records.append(record)
        endpoints = [("readme", "/readme", None), ("root_files", "/contents", None),
                     ("latest_stable_release", "/releases/latest", None),
                     ("open_issue_sample", "/issues", {"state": "open", "sort": "updated", "per_page": 8})]
        for label, suffix, params in endpoints:
            try:
                data = client.get(root + suffix, params)
                if label == "readme":
                    if data.get("encoding") != "base64" or not data.get("content"):
                        record[label] = {"html_url": data.get("html_url"), "text": None, "not_available_inline": True}
                    else:
                        text = base64.b64decode(data["content"]).decode("utf-8", errors="replace")
                        record[label] = {"html_url": data.get("html_url"), "sha": data.get("sha"),
                                         "text": text[:24000], "truncated": len(text) > 24000}
                elif label == "root_files":
                    record[label] = [{key: item.get(key) for key in ("name", "type", "path", "sha", "html_url")} for item in data] if isinstance(data, list) else []
                elif label == "latest_stable_release":
                    record[label] = {key: data.get(key) for key in ("html_url", "tag_name", "name", "created_at", "published_at", "prerelease", "target_commitish")}
                    record[label]["body_excerpt"] = (data.get("body") or "")[:4000]
                    record[label]["not_first_release_date"] = True
                else:
                    record[label] = [{**{key: item.get(key) for key in ("number", "html_url", "title", "created_at", "updated_at", "comments")},
                                      "body_excerpt": (item.get("body") or "")[:1600]} for item in data if "pull_request" not in item]
                record["checks"][label] = "fetched"
            except FetchError as exc:
                # 404 on these optional endpoints is an observed absence, not a failed run.
                if exc.status == 404:
                    record[label] = None
                    record["checks"][label] = "not_found_or_not_visible"
                else:
                    record["checks"][label] = "failed"
                    errors.append(problem(name + ":" + label, exc))
                if exc.stop:
                    break
            except (ValueError, TypeError, KeyError):
                record["checks"][label] = "failed"
                errors.append({"scope": name + ":" + label, "status": None, "message": "Unexpected endpoint data"})
        if client.blocked:
            break
    return {"repositories": records, "errors": errors, "requested_repositories": len(names),
            "retrieved_repositories": len(records)}


def bounded(low, high):
    def parse(value):
        number = int(value)
        if not low <= number <= high:
            raise argparse.ArgumentTypeError(f"Expected {low}..{high}")
        return number
    return parse


def parser():
    top = argparse.ArgumentParser(description=__doc__)
    top.add_argument("--version", action="version", version=VERSION)
    sub = top.add_subparsers(dest="mode", required=True)
    for mode in ("search", "inspect"):
        child = sub.add_parser(mode)
        child.add_argument("--out", required=True, type=Path)
        child.add_argument("--cache-dir", type=Path)
        child.add_argument("--refresh", action="store_true")
        child.add_argument("--timeout", type=bounded(1, 120), default=20)
        child.add_argument("--max-requests", type=bounded(1, 200), default=60)
        if mode == "search":
            child.add_argument("--query", action="append", required=True)
            child.add_argument("--per-query", type=bounded(1, 100), default=15)
            child.add_argument("--pages", type=bounded(1, 3), default=1)
            child.add_argument("--sort", choices=["best-match", "stars", "updated"], default="best-match")
        else:
            child.add_argument("--repo", action="append", required=True, type=normalize_repo)
    return top


def main(argv=None):
    args = parser().parse_args(argv)
    inputs = args.query if args.mode == "search" else args.repo
    if len(inputs) > 12 or any(not value.strip() for value in inputs):
        print("Provide 1..12 nonempty inputs", file=sys.stderr)
        return 1
    if args.out.exists():
        print("Output already exists; use a new snapshot path", file=sys.stderr)
        return 1
    client = Client(args)
    started = now()
    result = search(client, args) if args.mode == "search" else inspect(client, args)
    output = {"skill": "github-everything", "version": VERSION, "mode": args.mode,
              "started_at": started, "finished_at": now(), "partial": bool(result["errors"]),
              "requests": client.requests, "cache_hits": client.hits, **result, "http_evidence": client.evidence}
    try:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with args.out.open("x", encoding="utf-8") as handle:
            json.dump(output, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
    except OSError as exc:
        print(f"Unable to save snapshot ({type(exc).__name__})", file=sys.stderr)
        return 1
    print(json.dumps({"output": str(args.out), "repositories": len(result["repositories"]),
                      "partial": output["partial"], "search_incomplete": result.get("search_incomplete", False),
                      "requests": client.requests, "cache_hits": client.hits}, ensure_ascii=True))
    return 2 if output["partial"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
