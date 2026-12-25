# 批量检索与证据采集

脚本 `../scripts/github_research.py` 使用 Python 3.10+ 标准库，公开 GitHub REST API，只发 GET 请求，无需安装 Python 包或额外模型 key。优先使用当前环境已提供的合适连接器；脚本适合批量收集可追溯快照。

## 调用

在命令行中将脚本路径替换成该 skill 下的实际绝对路径。Windows 可用已经存在的 Python，或 `uv run --python 3.12`。不要为运行脚本修改用户原有项目的依赖。

```text
python <skill>/scripts/github_research.py search --query "document parsing" --query "PDF structured extraction" --per-query 15 --out <研究目录>/candidates.json
python <skill>/scripts/github_research.py inspect --repo owner/project --repo https://github.com/owner/other --out <研究目录>/shortlist-evidence.json
```

尖括号表示需要替换的命令参数，不要原样执行。默认搜索按相关度，不预设 Star 下限；按需使用 GitHub 查询限定符，例如 `archived:false`、`language:Python`、`created:起日..止日`。`--sort stars` 仅用于寻找受关注的基线，`--sort updated` 不等于按发布时间排序。

选项：

- `search`：可重复 `--query`，每条查询默认 15 项、1 页；用 `--pages` 最多 3 页、`--per-query` 最多 100 项。结果按仓库去重并保留命中查询。单次最多 12 条查询。
- `inspect`：可重复 `--repo`，最多 12 个，获取仓库元数据、README 文本、根目录文件名、最新正式 release 和少量 open issue。具体实现仍需继续读取对应文件和真实测试。
- 两者通用：`--out` 必填且不覆盖已有文件；`--cache-dir` 可缓存成功响应，默认缓存 1 小时；`--refresh` 跳过缓存，`--max-requests` 默认上限 60，`--timeout` 默认 20 秒。
- 缓存仅在显式指定目录时启用，并按认证身份隔离。最新信息需要 `--refresh`，输出保留缓存采集时间和来源。不要在 skill 安装目录保存研究数据或缓存。

脚本自动读取环境中的 `GITHUB_TOKEN` 或 `GH_TOKEN`，不会打印密钥，也不读取项目 .env。未配置 token 时尝试公开访问。遇到限流立即保存部分结果并给出状态，不自动长时间等待；网络/服务端瞬时故障最多重试两次。`partial=true`、错误和 `incomplete_results` 必须在报告中体现。退出码 0 表示请求过程完成；2 表示部分请求失败（已保存 JSON）或命令参数不合法（显示用法、不产生快照）；1 表示输入数量或输出文件问题。退出码 0 不能证明检索覆盖完整。

## 搜索覆盖与反查

用于开放选型、找底座或探索产品。精确核实指定仓库、找一个具体算法时按需缩小范围，不强制走完整流程。

### 从用户效果找产品类别

先写一句“用户做什么，希望得到什么”，再列可能实现该效果的不同类别。类别是待检索的路线，不是预先决定的方案。优先找能端到端交付效果的产品，再查模块能补什么；用户未要求某技术栈时，不用它提前筛掉完整方案。

复杂需求先按职责拆开，确保每项核心效果都有发现查询。例如，“多个 Agent 在不同对话和项目之间交接工作”至少包含以下不同问题，可据实际需求取舍：

| 关键职责 | 需要比较的路线 | 不绑定品牌的查询示例 |
| --- | --- | --- |
| 决定谁执行、如何接管或返回结果 | 控制权交接、子任务委派、流程编排 | `agent handoff delegation orchestration` |
| 决定接收方看到什么信息 | 历史筛选、压缩、检索、长期记忆 | `agent context compaction session memory` |
| 将任务准确送达并恢复执行 | 外部执行接口、原生会话、工作目录、运行状态 | `coding agent session resume workspace` |

按职责检索和按产品类别检索相互补充。统一工作台可能覆盖多项职责；单独搜共享记忆则无法判断任务交接方案。此例用于说明拆法，不是所有任务必查的固定目录。

例如，“在多个 Agent 之间切换还能继续工作”可以对应统一工作台、Agent IDE、会话历史搜索、共享记忆、远程执行、配置资产同步。只搜 memory/history 会系统性遗漏工作台类产品。按实际需求取用这些类别，不把它变成每个任务的固定清单。

又如，“多个资讯视频变成一段动画”同时考虑带编辑时间线的视频产品、动画生成、素材分析与编排，不把搜索直接收窄成字幕提取。能力模块与完整产品分别保留，比较实际缺口后再决定是否组合。

搜索记录可以用一小段表格或条目表示：

```text
关键职责 → 类别/路线 → 实际查询与发现渠道 → 代表基线及后继 → 已读证据 → 取舍/待核实项
```

### 分开做发现和核实

- **发现完整产品**：使用产品类别和任务词，不要求命中用户列出的所有品牌。组合各个硬条件导致零结果时，先放宽查询再到候选中核实，不能直接判定市场没有方案。
- **补能力和兼容性**：按实际接口、操作系统、客户端和存储格式核实。少一个客户端字符串不是淘汰理由；是否确实不适配要读支持表、接口或实现。
- **建立主流比较基线**：在少数候选上深入前，从该路线的官方 related/alternatives、迁移文档、项目话题或高质量目录找代表方案。将与用户目的相关的主流方案列入比较，附原始依据和保留、排除或待查理由。相关度排序和按 Stars 找基线可以互补；总 Stars 不证明近期热门。该领域没有有效基线时记录缺口，不强凑大项目。
- **追踪归档、改名与后继**：核实官方说明，分别记录旧项目的机制参考价值和当前采用路径。项目已被接替不代表应从调研中消失；后继项目也不能继承未经核实的能力判断。同名、改名和迁移均用明确的 `owner/repo` 与来源区分。
- **保留新项目与小众方案**：近期发布窗口单独查，成熟项目作对照；小众需求追踪调用方、依赖、论文作者和相关实现，不设置统一 Star 下限。

示例查询方向（根据实时术语调整，不要求全部使用）：

```text
完整产品：agent workspace / multi-agent IDE / agent orchestration
相邻入口：remote coding agent / mobile agent control
能力与适配：session history / shared memory / CLI session resume
```

查询可以使用 `in:name,description,readme` 等限定，但要意识到匹配范围与返回上限的影响。同一小类换几个同义词不算覆盖了不同路线。awesome 集合、教程、镜像和官方主项目分清，不能把教程列表当成可部署产品。

### 模糊名称与新增线索

用户记不清名字时，同时查原写法与有依据的近似写法、别名和同名仓库，结合作者、官网和产品定位确认。未确认时简短标明猜测；必要时问链接，仍可推进其他调查。

用户补充知名项目时，先验证身份和适配，再用同一成功标准重比已有候选。记录之前漏掉的是类别、关键词、排序、错误淘汰还是证据不足；沿遗漏类别补查同类，不能仅把用户给的名字加进原名单就称完成。

回看实际查询和阅读记录后再解释漏检原因。用户目的已经清楚时，先检查职责拆分、品牌词过多、缺少基线反查或过早收敛的问题。更新覆盖记录和受影响的结论，避免把事后补查写成原本已经核实。

### 提交前查漏

根据覆盖记录逐项检查：

- 每项关键职责是否有实际查询、代表路线和可追溯的已读来源；未覆盖部分是否明确标出。
- 相关主流基线是否进入比较，归档、迁移或被接替的候选是否追到官方后继。排除基于适配证据，不能仅因它不是熟悉项目。
- 如果推荐清单全是小模块，是否回查完整产品；准备组合多个项目时，是否先比较单项目覆盖范围和额外集成收益。

覆盖记录放在调研报告中，可按职责各写一个简短条目，无需把过程表全部塞进用户的简报。不要求固定项目数量，也不维护必选项目名单。

停止条件是关键职责和相关主流基线已有证据、剩余未知项清楚，且跨路线反查的新增线索主要重复。几个候选能分别满足需求时，仍需完成基线比较；同一类查询的重复率不能代表其他职责已经覆盖。网络、配额或时间使覆盖不足就明确标为有限调研，不能用 `incomplete_results=false`、查询条数或重复率代替覆盖判断。不承诺穷尽 GitHub。

## 快照能证明什么

- `created_at` 是仓库创建时间；`pushed_at` 是 push 时间；`updated_at` 还可能反映其他仓库活动。均不直接等于首个公开版本日期。
- latest release API 返回最新的非草稿、非预发布 release，不保证其发布时间是全部 release 中最晚，也不是首发日期。需要首发或预发布记录时进一步查 releases/tags 和作者公告。
- `open_issues_count` 包含 pull request，不可原样写成“未解决缺陷数”。issue 端点也包含 PR，脚本会过滤 PR，但抽样不保证拿到指定数量的真正 issue。
- `license` 是元数据识别结果。`null` 或 `NOASSERTION` 需要继续读实际文件；代码、模型、示例素材的许可可能不同。
- README 的文本限长会在输出中标记。根目录列表只是索引，缺少某个文件不能证明整个仓库没有对应实现。
- 当前 Star 不能证明近期增长。以后有相同仓库的两个真实采集快照，才可计算对应区间差值，并处理改名、转移等情况。

## 官方接口依据

修改脚本后，可从 skill 目录执行 `python -m unittest discover -s scripts/tests -v`。这些离线回归检查覆盖去重、限流保留、证据状态、缓存身份隔离和输出保护；真实接口兼容性仍需另做联网测试。

接口变化时优先查以下官方资料，不依赖本文件推断现状：

- https://docs.github.com/en/rest/search/search#search-repositories
- https://docs.github.com/en/rest/repos/repos#get-a-repository
- https://docs.github.com/en/rest/repos/contents#get-a-repository-readme
- https://docs.github.com/en/rest/releases/releases#get-the-latest-release
- https://docs.github.com/en/rest/issues/issues#list-repository-issues
- https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api
