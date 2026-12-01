# ResearchDaily Agent 交接文档

本文是接手 ResearchDaily 日常早报工作的 Agent 的操作说明。目标不是产出“论文链接列表”，而是交付一份可追溯、已全文核验、不会重复推荐的中文学术早报，并维护其网页归档与反馈闭环。

## 双 Agent 模式

当前默认采用 Antigravity 与 Codex 的顺序交接，详细状态机和文件契约见 [ANTIGRAVITY_CODEX_HANDOFF.md](ANTIGRAVITY_CODEX_HANDOFF.md)。Antigravity 负责发现、初筛、全文审阅、总结和冷读，并交付 `content_ready` 内容包；Codex 负责最终选择、网页卡片组织、归档导出、构建、上线和反馈回流。Antigravity 不执行 `generate --commit`、`export-site` 或改写网页产物；Codex 不在没有具体缺口时重做文献搜索或科学审阅。

## 1. 当前职责与交付物

Antigravity 在每个自动运行日（`Europe/London` 时区的周一至周六 07:00 或 07:15）准备内容包；Codex 在 08:15 仅处理状态为 `content_ready` 的当日交接单。周日不补发。用户要求跳过 **2026-12-02**，两方均不得生成、渲染、发布或补发该日期。手动运行可以使用用户指定日期，但不得未经明确要求重写既有 edition。

一份合格 edition 的交付链如下：

```text
Antigravity：目录/媒体发现 → 初筛并持久化 → 全文阅读与结构化审阅 → 内容预览和冷读 → `content_ready` 内容包
Codex：最终去重选择 → 网页卡片组织 → 日期归档 → 构建/验证 → 发布站点 → 反馈回流
```

正式早报有五栏、最多 8 项：

| 栏目 | 数量 | 主要内容 |
| --- | ---: | --- |
| 核心兴趣 | 2 | HCI、UbiComp、交互与感知；会议优先 |
| 邻近领域 | 2 | AI、视觉、机器人、Health AI 等技术扩展 |
| 重量级内容 | 2 | Nature/Science 及同级来源中，与研究直接相关的工作 |
| 其他领域 | 1 | 与主线无须相关、但值得跨域理解的研究 |
| AI 新动向 | 1 | 已完整阅读的中文 AI 原创媒体文章；不是论文报道 |

这是上限也是目标。质量、访问或题材不够时，显示缺项和原因；绝不凑数、扩容或拿不合格工作替代。阅读时长约 30 分钟只是读者侧提示，不是删掉合格文章的硬限制。

## 2. 开始前：先读什么、先确认什么

项目根目录为本文件所在目录。接手每日运行时，按以下顺序完成只读检查：

```bash
python3 scripts/research_daily.py init
python3 scripts/reading_preferences.py profile
python3 scripts/research_daily.py discovery-plan --date YYYY-MM-DD
python3 scripts/research_daily.py list-candidates --limit 30
```

随后阅读并遵守这些文件：

- `.agents/skills/academic-morning-brief/SKILL.md`：早报总规则和完整流程。
- `.agents/skills/literature-discovery/SKILL.md`：目录优先的发现、初筛和持久化规则。
- `.agents/skills/personal-paper-reading/SKILL.md`：只能如何使用已建立的阅读偏好。
- `.agents/skills/academic-morning-brief/references/editorial-policy.md`：全文、质量、证据和通俗表达标准。
- `.agents/skills/academic-morning-brief/references/review-schema.md`：审阅 JSON 的必填字段。
- `.agents/skills/academic-morning-brief/references/section-routing.md`：最终栏目归类、重量级内容和补充说明规则。
- `.agents/skills/literature-discovery/references/handoff.md` 与 `references/ai-frontier.md`：候选/初筛交接接口及第五栏媒体规则。

`discovery-plan --date` 是当日临时要求的唯一依据；不要直接从 `config/interests.json` 猜测哪些临时 focus 仍有效。临时 focus 不等于长期阅读偏好，过期后自动失效。读取 `profile` 后，只能应用其中 `active` 的偏好，不能把候选假设、一次对话或自己的写作习惯当作用户偏好；须把实际应用的 preference ID 写入当天 `data/run-YYYY-MM-DD.json`。

自动任务还应将当前新建对话命名为 `每日学术早报 · YYYY-MM-DD`。仅改自动任务当前会话，改名失败不阻断流程。

## 3. 日常执行流程

### A. 发现与初筛

1. 从 `discovery-plan` 返回的 `skill` 路径加载发现模块；当前为 `.agents/skills/literature-discovery/SKILL.md`。不要用固定关键词批量搜索替代它。
2. 先检查近七期已推荐内容、现有候选、延后项和 source checkpoint，避免重复读已服务论文，也避免把尚未读完的候选误判为已淘汰。
3. 从官方会议/期刊目录、正式 proceedings、issue 或 online-first 列表开始发现。会议/专业来源和高影响期刊是两条独立路线；OpenAlex 仅用于补元数据、引用和合法开放版本。确有栏目缺口时，才使用带理由记录的补充检索。
4. 各栏独立寻找候选，保证核心至少覆盖不同问题；重量级内容显式建立 `ai_robotics` 与 `hci_ubicomp_health` 两个候选 lane。不要因某个临时主题而把全部栏目都压成同一主题。
5. 导入最小、真实的元数据，再保存 source scope/checkpoint 和初筛决定：

```bash
python3 scripts/research_daily.py import-candidates /path/to/candidates.json
python3 scripts/research_daily.py record-discovery /path/to/discovery.json
```

候选导入需要真实标题、完整作者、年份、日期（有则填）、venue、work type、DOI/arXiv（有则填）、原始 URL、来源和 track。初筛决定只能是 `shortlist`、`defer`、`reject` 或 `access_blocked`，并给出具体理由；它不是全文审阅，也绝不能设置 `full_text_read: true`。

6. 每次源访问都持续写入 `data/run-YYYY-MM-DD.json`：访问的目录范围/时间窗、游标和是否完整、候选 ID、主题/会话覆盖、补充查询及原因、访问失败、待办和真实剩余缺口。小样本不能宣称已穷尽一个领域。

### B. 全文阅读与审阅

对候选逐篇确认身份、正式同行评审状态、撤稿/更正状态、全部作者、venue 及合法全文入口。全文阅读至少覆盖问题、相关工作、方法、数据/研究设计、结果、消融或定性证据、讨论、局限，以及支撑核心论点的附录。

合法访问顺序是：官方开放页 → 作者稿/机构库/arXiv/PMC 等合法版本 → 用户在浏览器完成机构/出版社授权。不得绕过付费墙、索取凭据、从摘要或新闻编写论文总结。默认不要下载/保存 PDF；仅存访问 URL、元数据和原创审阅。

读完后，依据 `review-schema.md` 建立 JSON，并立即写入，便于重试和断点续跑：

```bash
python3 scripts/research_daily.py record-review /path/to/full-text-review.json
```

每篇新审阅的 `reviewer_notes` 至少有独立一行 `topic: specific_lowercase_topic`。前三栏（核心、邻近、重量级）还必须记录：

```text
novelty_verdict: substantive|incremental|unclear
novelty_evidence: 最接近先例 → 准确增量 → 证明其有意义的证据
```

只有 `substantive` 且 `innovation_score >= 7.5` 的论文可以进入前三栏。顶刊/顶会、复杂硬件、换器件、包装制造或小幅指标提升都不是实质性创新的证明。所有入选项（包括其他领域与第五栏）都需要能公开展示的、具体的创新判断和依据。

重量级内容另需：

```text
domain: ai_robotics|hci_ubicomp_health|...
research_fit: direct|indirect|outside
research_connection: 与本项目问题、方法、系统或评估的具体直接联系
```

只有 `research_fit: direct` 可以留在重量级内容；至少一篇需紧密覆盖 HCI/UbiComp/Sensing 或 Health AI，不能用普通临床、生物、生态工作凑位。

若 `discovery-plan --date` 返回当前临时 focus，只有阅读全文后、确有任务和验证对应时才写 `focus_matches`、`focus_reason` 及要求的应用/实现字段。关键词相似不够。focus 已过期时，不应用其 bonus 或旧标签。

### C. 第五栏：AI 新动向

当前模式为 `media_only`。第五栏只能是配置中中文 AI 公众号或官方同文网站的原创访谈、分析或实质性应用报道；必须阅读全文并显示“媒体文章／非学术论文”。论文报道仅能作为其他栏目的找论文线索，不能占第五栏，也不能拿来规避全文论文阅读。

先完整检查各配置媒体源最近 30 天；若仍无合格文章，扩展到 90 天并做第二个有界批次。若仍为空，保存每个源/窗口、读完或受阻情况和具体质量/访问理由，留下空位。媒体审阅须用 `work_type: media-article`，填真实署名、日期、媒体、URL，且 `reviewer_notes` 包含：

```text
content_type: media_article
peer_review_status: not_applicable
article_type: interview|analysis|application_report
primary_contribution: ai_insight|ai_method|ai_capability|ai_application|interaction
frontier_delta: ...
primary_sources: 实际核验的第一手 URL，或明确哪些未独立核验
```

不得借用底层论文 DOI/arXiv，不得虚构实验、引用、阅读量或测量结果，也不得因媒体名气/热度放宽质量门槛。

### D. 生成、冷读、提交与归档（Codex 阶段）

先预览，后提交：

```bash
python3 scripts/research_daily.py generate --date YYYY-MM-DD
python3 scripts/research_daily.py generate --date YYYY-MM-DD --commit
python3 scripts/research_daily.py export-site --date YYYY-MM-DD
```

第一条只能用于检查，不可省略。阅读生成后的 Markdown 或网页卡片（不能只看私人审阅笔记），模拟不了解论文的读者复述：研究对象/任务是什么、旧做法的具体限制是什么、本文实际改了哪一步、什么证据支持、边界在哪里。解释中先给具体对象与任务，再给旧流程限制、实际操作变化、测量结果/边界；首次出现的必要术语要在原处解释。读者会混淆指代、补出不存在的步骤或无法说清比较对象时，重写后再检查。

`--commit` 会永久登记本期入选 ID，默认不再推荐。提交前还要检查：

- 每栏数量不超过上限，且缺项没有被弱候选填补；
- 同一 `topic` 每栏最多一次、整期最多两次，并与前七期做轮换；
- DOI/arXiv/规范化标题身份不与全部历史推荐重复；正式版与预印本不重复占位；
- 每张卡片分开说明作者主张、实验直接证明的内容、以及尚未验证的推断；
- 所有焦点、分数、作者、年份、链接和引用指标都有对应来源/日期。

`export-site` 会写入 `sites/research-daily/site/archive/YYYY-MM-DD/index.html` 并刷新 archive 首页。既有日期是不可变版本：只有用户明确要求修订/补充时，才先做快照并使用 `--replace`。经用户明确授权的“未完成阅读笔记”可以用 `--supplements` 加入同一渲染模板，但它们必须醒目显示 pending，且不计入正式名额、推荐账本或全文审阅。

### E. 网页构建和发布（Codex 阶段）

导出后执行：

```bash
node sites/research-daily/scripts/build-worker.mjs
node sites/research-daily/scripts/validate-worker.mjs
```

发布前确认新日期 archive 存在、历史 archive 未变化、每张卡片有稳定 ID 和反馈 hook、栏目计数正确。只编辑 `sites/research-daily/site/`、`worker/`、`.openai/hosting.json` 和 `migrations/0000_feedback.sql` 等实际构建输入；`sites/research-daily/dist/` 是构建产物，不手改。当前 `build-worker.mjs` 将这些输入复制和打包到 `dist/`。

网站反馈是开放文本。每期先读原文，再分别记录可用信号（兴趣、反感、问题、方法/领域倾向、解释深度和证据担忧）及不确定性；一条意见可能同时包含多种甚至冲突信号。用户当期明确需求优先于已学习的偏好；不要从一次喜欢、沉默、或助手回答中学习长期偏好。

## 4. 必须遵守的红线

1. **全文优先**：摘要、搜索摘要、新闻、其他模型总结、标题或 snippet 均不能作为论文结论依据；没有完整合法全文就不推荐。
2. **质量优先**：每栏都执行质量门槛，缺项优于凑数；venue 声望不能替代研究质量或创新证据。
3. **永久去重**：已提交论文不得再次占常规名额。实质版本变化只能作为明确标记的更新，且不占普通配额。
4. **诚实记录状态**：把科学拒绝、访问受阻、尚未读完、主题冲突分别记录。时间经过、低优先级或小样本都不是“没有好论文”的理由。
5. **不以耗时为截止条件**：持续用延后候选、更多目录批次和后备时间窗补缺，直到满足数量和研究覆盖，或留下具体、非时间性的外部阻碍。
6. **不绕访问控制**：需要订阅时让用户在浏览器授权；不索取密码、不绕过付费墙、不在未经要求时保存 PDF。
7. **不把短期要求学成长期偏好**：临时 focus 只在日期和栏目内有效；个人偏好只来自满足证据门槛、已激活的 profile 条目。
8. **归类按贡献，不按来源标签**：期刊/会议、主题词、出版商和 peer-review 状态不是最终栏目。重量级内容必须有直接研究连接；第五栏必须是媒体原创文章。
9. **历史版本不可随意修改**：既有早报、网页归档和已发布内容只在用户明确授权纠错/追加后修改，并验证其他日期未受影响。
10. **保持最小持久化**：保存元数据、原始 URL、审阅和状态；不镜像全文库、整站目录或 PDF。

## 5. 当前交接状态（截至 2026-11-29）

- 最新完整 edition 是 **2026-11-28**，状态为 `committed_publish_pending`；8 个位置均满（2+2+2+1+1），54 分钟为建议阅读时长。
- 已生成 `briefs/2026-11-28.md`（本地生成文件）和 `sites/research-daily/site/archive/2026-11-28/index.html`；历史与新 archive 的哈希核验已通过。
- 网站构建、Worker 验证、8 个 innovation card 和反馈绑定检查均已通过。最近一次网站发布是异步 pending，URL 为 <https://research-daily-brief.dynamiclatte1.chatgpt.site/>；不要把 pending 当成功，也无需无意义轮询。
- `2026-11-29` 仍有临时 focus `optical_health_motion_2026w48_v1` 生效，仅作用于核心/邻近/重量级：健康、动作或肌肉运动的光学测量必须有端到端验证；`hardware_primary` 不得进入前三栏。2026-11-30 起失效。
- 最近运行保留但未拒绝的工作：Sleep-risk 的 SI/外部验证仍未解决、PGO 尚未读完、LingBot Mapv2/Navi 技术报告无可读全文、Treellis 全文访问受阻。它们不应被当作科学淘汰；访问条件变化或栏目缺口出现时可复查。
- 工作树已经包含其他人的未提交改动、生成数据和历史 archive。接手者应保留无关改动，不用 reset/checkout 覆盖它们；仅在自身改动范围内工作。

## 6. 常用文件定位

| 用途 | 路径 |
| --- | --- |
| 主命令与 SQLite 状态逻辑 | `scripts/research_daily.py` |
| 长期兴趣、配额、临时 focus | `config/interests.json` |
| 来源登记（含第五栏媒体源） | `config/sources.json` |
| 发现模块配置 | `config/discovery.json` |
| 每日运行记录 | `data/run-YYYY-MM-DD.json` |
| 初筛/source checkpoint | `data/papers.sqlite` 与 `data/discovery/` 记录 |
| 全文审阅输入样例 | `data/reviews/` |
| 本地早报输出 | `briefs/YYYY-MM-DD.md` |
| 网页源码与归档 | `sites/research-daily/site/` |
| Worker 与当前 D1 迁移输入 | `sites/research-daily/worker/`、`sites/research-daily/migrations/0000_feedback.sql` |
| 测试 | `tests/` |

完成脚本或规则改动后，运行：

```bash
python3 -m unittest discover -s tests -q
```

如本文件与项目 skill 冲突，以 `.agents/skills/academic-morning-brief/SKILL.md` 及其直接引用的规则文件为准；本文应随流程和配置变化同步更新。
