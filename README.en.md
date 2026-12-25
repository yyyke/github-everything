# github-everything

[简体中文](README.md) | **English**

**Have a task? Find an open-source project you can use.**

Give your AI a requirement, idea, or project link. Find what already exists, then decide whether to use it, adapt it, or build something yourself.

## Why I made this Skill

> I had an idea and dove straight into development. Only after building it did I discover mature open-source projects that already covered much of what I needed. I could have started there.

That experience is why I want to make this a habit: **Before you build, search open source. Use what fits. Adapt what is close.**

## When to use it

| Your goal | How it helps |
| --- | --- |
| **Need something? Check what already exists.** | Find ready-to-use tools. Before developing, compare what you can reuse or adapt and what still needs to be built. |
| **Want to learn? Explore a real project.** | Find projects suited to your level, or unpack a project or article you saved. Understand the core ideas, files to read first, and exercises to try. |
| **Following trends? Discover useful projects.** | Find recent launches and projects gaining attention, with their purpose and the evidence behind their popularity. |

Get **a preferred option, reasons it fits, costs and requirements, remaining gaps, and a practical next step**.

## AI agents you can use it with

This is a Skill for an AI assistant. Use the same `github-everything` folder with the loading methods below.

### Common agents in China

| Agent | How to add it | Official documentation |
| --- | --- | --- |
| TRAE CN | Open Rules and Skills in Settings, then add a local skill under Skills. | [Skills](https://docs.trae.cn/ide/skills) |
| WorkBuddy | Open the Skills Market, choose Import Local Skill, and select the folder containing `SKILL.md`. | [Skills Market](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) |
| CodeBuddy IDE / CLI | Place the folder at `.codebuddy/skills/github-everything/` in your project. | [Skills](https://www.codebuddy.cn/docs/skills) |
| Qoder CN | Open Extensions → Skills → Add Skill → Upload Skill. | [Skill settings](https://docs.qoder.cn/gui/settings/skills) |

### Common international agents

| Agent | How to add it | Official documentation |
| --- | --- | --- |
| OpenAI Codex | Place the folder at `.agents/skills/github-everything/` in your project. | [Agent Skills](https://developers.openai.com/codex/skills/) |
| Claude Code | Place the folder at `.claude/skills/github-everything/` in your project. | [Skills](https://code.claude.com/docs/en/skills) |
| Cursor | Place the folder at `.cursor/skills/github-everything/` in your project. | [Agent Skills](https://cursor.com/docs/context/skills) |
| Gemini CLI | Place the folder at `.gemini/skills/github-everything/` in your project. | [Agent Skills](https://geminicli.com/docs/cli/skills/) |
| GitHub Copilot | Place the folder at `.github/skills/github-everything/`; use a client that supports Agent Skills. | [Agent Skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Qoder IDE / CLI | Place the folder at `.qoder/skills/github-everything/` in your project. | [Skills](https://docs.qoder.com/skills/overview) |

These loading methods were checked against official documentation. This Skill has not been tested end to end in every listed agent. Client version, web research tools, and file permissions affect actual availability.

Paths are relative to the project where your agent works, including on Windows. Copy the **whole folder**, keeping `SKILL.md`, `references/`, `scripts/`, and `agents/` together. See each agent's documentation for user-level installation.

Other agents that can read local files and search the web can also read `SKILL.md` and its relevant references, then follow the workflow manually. This does not imply native installation or automatic skill discovery.

## Get started

1. Download and extract this repository. Name the folder containing `SKILL.md` `github-everything`.
2. Add it to your agent using the table above. Refresh or reopen the session if your client requires it.
3. Describe what you want to accomplish, your computer, and any cost or privacy requirements.

If you need help installing, give a local-file-capable agent the folder location and say:

```text
Read SKILL.md in this folder and install github-everything using this agent's official method.
Keep its supporting files. If this version does not support it, explain why.
Do not modify other existing skills.
```

Then ask naturally: “Find an open-source tool that can…” You can also explicitly say “Use github-everything to…” Automatic selection depends on the host agent; name the skill if it is not picked up.

## Things you can ask

<details>
<summary>Show prompts you can send to your AI</summary>

### Check what exists before you build

```text
I want to build a tool that turns meeting recordings into minutes and action items. Do not write code yet.
Find mature open-source projects first. Compare usability, Chinese-language support, costs, and cloud uploads.
If one already meets the need, explain how to use it. Otherwise, recommend a project to adapt and explain the gaps.
I use Windows and prefer minimal setup. Give me one preferred option first.
```

### Learn from a project, including one you saved

```text
I know a little Python and want to build a small app that answers questions about uploaded documents.
Find beginner-friendly open-source projects. Explain their core ideas and which files to read first.
Give me a small exercise to check my understanding. Explain model dependencies and costs.
If I provide a saved project or article, find the original repository, verify the claims, and assess whether it suits my level.
Reference link: [optional: paste a link]
```

### Discover today's new or trending projects

```text
Find open-source projects created today or suddenly gaining attention.
Prioritize AI tools and apps useful to ordinary users. Separate new launches from trending projects.
Pick up to five worth seeing. Explain what they do, why they matter, usability, costs, and setup.
Include repository links, research date, timezone, and evidence of popularity.
Do not invent daily star gains when reliable data is unavailable; fewer results are fine.
```

</details>

## Before you use it

- **No separate model API key is required by this Skill.** It uses your current agent's model and tools. Your AI service or recommended projects may have their own costs.
- **Recommendations state what was checked.** Reading documentation, inspecting key code, and running a project are different levels of verification. Untested results remain unverified.
- **Installation, tests, and deployment follow your authorization.** Ask for research only, or request a small trial with synthetic data in a temporary directory.
- **Discovery runs when invoked.** Automatic daily research or delivery needs scheduling in your host agent. This Skill does not run a background service or push reports itself.
- **Not every matching project has an easy installer.** Ask for GUI apps or ready-to-install tools if that matters; unmet requirements will be explained.

Found a useful project with it? A Star or a note about your request and the tool you chose helps others discover it.

<details>
<summary>Skill rules and research methods</summary>

The agent instructions and detailed research references are currently in Chinese.

- [Core skill instructions](SKILL.md)
- [Clarification, validation, and sharing](references/decision-workflow.md)
- [Search and evidence collection](references/research-method.md)
- [Reports and evidence](references/report-contract.md)

</details>
