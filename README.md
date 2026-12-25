# github-everything

**简体中文** | [English](README.en.md)

**有需求？这个skill帮你找开源项目，直接用！**

告诉 AI 你想做什么，帮你找到能直接用、值得学、适合改造的开源项目，并讲清楚怎么用、要花多少钱、有哪些限制。

少盲搜，少试错，少重复造轮子。

## 能帮你做什么

| 你想做什么 | 它帮你完成什么 |
| --- | --- |
| 找工具解决问题 | 按你的需求找现成项目，优先挑出适合直接使用的方案，说明安装方式和使用门槛。 |
| 发现新项目、追踪热点 | 查找近期新建或走热的项目，说明用途、关注理由和热度依据。 |
| 跟着开源项目学技术 | 找适合当前水平的项目，解释核心思路，指出先读哪些文件、先做什么小实验。 |
| 看懂收藏的项目或文章 | 从链接追到原仓库，核实它能做什么、适合谁用、是否有可安装版本。 |
| 在几个项目里做选择 | 比较功能、费用、安装难度和关键限制，给出首选与取舍理由。 |
| 把想法做成自己的产品 | 先理清使用场景，再找能复用、改造或组合的底座，说明缺口和最小验证方案。 |

找到之后，你会知道：**优先用哪个、为什么适合你、哪里不满足、下一步怎么试。** 已有工具够用时，直接推荐使用。

## 可以在哪些 AI Agent 里用

这是给 AI 助手使用的 Skill。国内外常见 Agent 的安装入口如下；安装的是同一个 `github-everything` 文件夹。

### 国内常见 Agent

| Agent | 怎么添加 | 官方说明 |
| --- | --- | --- |
| TRAE CN | 设置中的「规则和技能」→ Skills，添加本地技能。 | [Skills](https://docs.trae.cn/ide/skills) |
| WorkBuddy | 「技能市场」→「导入本地技能」，选择含 `SKILL.md` 的文件夹。 | [技能市场](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) |
| CodeBuddy IDE / CLI | 放入项目的 `.codebuddy/skills/github-everything/`。 | [Skills](https://www.codebuddy.cn/docs/skills) |
| Qoder CN | 「扩展」→「技能」→「添加技能」→「上传技能」。 | [技能设置](https://docs.qoder.cn/gui/settings/skills) |

### 国际常见 Agent

| Agent | 怎么添加 | 官方说明 |
| --- | --- | --- |
| OpenAI Codex | 放入项目的 `.agents/skills/github-everything/`。 | [Agent Skills](https://developers.openai.com/codex/skills/) |
| Claude Code | 放入项目的 `.claude/skills/github-everything/`。 | [Skills](https://code.claude.com/docs/en/skills) |
| Cursor | 放入项目的 `.cursor/skills/github-everything/`。 | [Agent Skills](https://cursor.com/docs/context/skills) |
| Gemini CLI | 放入项目的 `.gemini/skills/github-everything/`。 | [Agent Skills](https://geminicli.com/docs/cli/skills/) |
| GitHub Copilot | 放入项目的 `.github/skills/github-everything/`；使用支持 Agent Skills 的客户端。 | [Agent Skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Qoder IDE / CLI | 放入项目的 `.qoder/skills/github-everything/`。 | [Skills](https://docs.qoder.com/skills/overview) |

上述加载入口已按官方文档核对，尚未逐一完成本 Skill 的端到端实测。客户端版本、联网检索和文件访问权限会影响实际可用性。

表中的路径相对于你的工作项目目录；Windows 也适用。复制**完整文件夹**，保留 `SKILL.md`、`references/`、`scripts/`、`agents/`，不要只复制一个文件。用户级安装方式见对应官方说明。

其他能读取本地文件并联网检索的 Agent，也可以先阅读本项目的 `SKILL.md` 和相关引用文件，再按规则执行。这属于手动引用；是否能自动发现、安装或触发技能，由宿主决定。

## 怎么开始

1. 下载本仓库并解压，把包含 `SKILL.md` 的文件夹命名为 `github-everything`。
2. 按上表添加到你使用的 Agent；按客户端提示刷新或重新打开会话。
3. 在对话里说需求：你要完成什么、用什么电脑、对费用和资料隐私有什么要求。

不熟悉安装，可以把文件夹位置交给能访问本地文件的 AI，发送：

```text
请检查这个文件夹里的 SKILL.md，按当前 Agent 的官方方式安装 github-everything，
并保留配套文件。当前版本不支持时请直接说明，不要修改其他已有技能。
```

安装后可以直接说「帮我找一个能……的开源工具」，也可以明确说「请使用 github-everything，帮我……」。自动触发取决于宿主 Agent；没有触发时请明确指定技能。

## 试着这样说

<details>
<summary>展开可直接发给 AI 的提问方式</summary>

### 找现成工具

```text
我想把 PDF 表格批量转成 Excel。我用 Windows，最好有界面，文件不要上传到云端。
帮我找现成的开源项目，优先推荐一个最适合我的。
说清楚怎么安装、有没有费用、哪些地方不满足要求。先只调研。
```

### 发现每天新增或走热的项目

```text
帮我找今天新增或突然热门的开源项目，优先 AI 工具和普通人能用的应用。
分开列出“今天新建”和“今天走热”，总共选最值得看的 5 个。
说明做什么、为什么值得关注、能否直接用、费用和安装门槛，并附仓库链接。
标明检索日期、时区和热度依据；没有可靠数据不要编造当天 Star 增量，不够就少列。
```

### 跟着项目学习

```text
我会一点 Python，想学会做一个“上传资料后可以提问”的小工具。
帮我找适合入门的开源项目，解释核心思路，告诉我先看哪几个文件。
最后给一个小实验，让我能判断是否理解了。依赖的模型和费用也说明白。
```

### 看懂收藏的链接

```text
我在文章里看到这个项目：[粘贴链接]
帮我追到原仓库，核实它能解决什么问题、适合谁用、有没有可安装版本。
我不太懂技术，请简要说明使用门槛和费用，分清官方介绍和实际验证过的内容。
```

### 比较几个方案

```text
我想在自己的电脑上整理会议录音，收藏了几个项目：[粘贴链接]
帮我比较安装难度、中文效果、资料是否上传和费用。
优先推荐一个，说明主要短板，以及该用什么小样本验证。
```

### 找能继续改造的底座

```text
我想做一个把多份资料整理成可编辑图解的工具，给不懂设计的人用。
先帮我理清最值得做的场景，再找已有产品和开源项目。
现成项目已经够用就直接告诉我；有改造空间再推荐底座。
说清楚改完能多做什么、主要难点和许可限制，并给一个最小验证方案。
```

</details>

## 使用前了解这些

- **不用另配一套模型密钥。** 沿用当前 AI 助手的模型和工具；AI 服务或推荐项目本身可能收费。
- **推荐会标明检查程度。** 已读官方说明、检查关键代码和实际运行过会分别说明。尚未验证的效果保持待验证。
- **安装、测试和部署按你的授权执行。** 可以说「先只调研」，也可以要求在临时目录用合成样本试跑。
- **每日发现按调用时检索。** 每天自动运行和推送需要宿主 Agent 的定时能力；本 Skill 自身不常驻、不提供定时推送。
- **不保证每次找到的项目都能直接安装。** 可以明确要求「只找有界面、能直接安装的」，不满足时会说明。

如果它帮你找到了合适的项目，欢迎点个 Star，也欢迎分享你怎么提问、最终用了哪个工具。

<details>
<summary>技能规则与调研方法</summary>

- [核心技能说明](SKILL.md)
- [需求收敛、验证与分享](references/decision-workflow.md)
- [检索与证据采集方法](references/research-method.md)
- [报告与证据约定](references/report-contract.md)

</details>
