# github-everything

[简体中文](README.md) | **English**

**Have a task? Find an open-source project you can use.**

Tell your AI what you want to do. Find open-source projects to use, learn from, or build on—with clear guidance on setup, costs, and limitations.

Spend less time searching, trying unsuitable tools, and reinventing the wheel.

## What it helps you do

| Your goal | What you get |
| --- | --- |
| Solve a practical problem | Existing projects matched to your needs, with a preferred option, setup instructions, and requirements. |
| Discover new and trending projects | Recent launches and projects gaining attention, with their purpose and the evidence behind the trend. |
| Learn from an open-source project | Projects suited to your level, explanations of the core ideas, files to read first, and a small learning exercise. |
| Understand a saved project or article | The original repository, verified capabilities, intended users, and available installable versions. |
| Choose between alternatives | A comparison of features, costs, setup difficulty, and limitations, followed by a recommendation and tradeoffs. |
| Turn an idea into a product | A clearer use case, reusable projects or components, remaining gaps, and a small validation plan. |

Know **what to choose, why it fits, what is missing, and how to try it**. When an existing tool already does the job, the recommendation can simply be to use it.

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

### Find a ready-to-use tool

```text
I need to batch-convert PDF tables into Excel files. I use Windows and prefer a GUI.
Files must stay on my computer. Find existing open-source projects and recommend one.
Explain setup, costs, and unmet requirements. Research only for now.
```

### Discover today's new or trending projects

```text
Find open-source projects created today or suddenly gaining attention.
Prioritize AI tools and apps useful to ordinary users. Separate new launches from trending projects.
Pick up to five worth seeing. Explain what they do, why they matter, usability, costs, and setup.
Include repository links, research date, timezone, and evidence of popularity.
Do not invent daily star gains when reliable data is unavailable; fewer results are fine.
```

### Learn through a project

```text
I know a little Python and want to build a small app that answers questions about uploaded documents.
Find beginner-friendly open-source projects. Explain their core ideas and which files to read first.
Give me a small exercise to check my understanding. Explain model dependencies and costs.
```

### Understand a saved link

```text
I found this project in an article: [paste link]
Find the original repository. Verify what it does, who it is for, and whether I can install it.
Explain requirements and costs in plain language. Distinguish official claims from tested results.
```

### Compare alternatives

```text
I want to organize meeting recordings on my computer. Here are projects I saved: [paste links]
Compare setup difficulty, Chinese-language performance, cloud uploads, and costs.
Recommend one, explain its main drawback, and suggest a small sample to validate the choice.
```

### Find a project to build on

```text
I want to turn several source documents into editable diagrams for people without design skills.
Help me choose a useful use case, then find existing products and open-source projects.
If something already meets the need, say so. Otherwise, recommend a foundation to adapt.
Explain the added value, main difficulties, license constraints, and a small validation plan.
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
