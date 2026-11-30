# Full-text review schema

Create a UTF-8 JSON object or JSON array and pass it to:

```bash
python3 scripts/research_daily.py record-review /path/to/review.json
```

Required object:

```json
{
  "paper_id": "p_identifier_from_list_candidates",
  "full_text_read": true,
  "full_text_url": "https://legitimate-full-text-location.example/paper",
  "access_method": "open_access | author_copy | institutional | publisher_account",
  "read_at": "2026-11-10T08:00:00+00:00",
  "plain_language_takeaway": "用没有行话的一两句话说清楚本文到底改变了什么、为什么值得关心。",
  "problem": "具体研究问题，以及这个问题为什么尚未解决。",
  "method": "用自己的话概括系统、数据、研究设计与比较对象。",
  "contributions": [
    "可验证的贡献一",
    "可验证的贡献二"
  ],
  "delta": "过去做法 → 限制 → 本文的准确改变 → 结果 → 代价或仍未解决的部分。",
  "evidence": "哪些实验支持哪些结论；哪里证据不足。",
  "limitations": "作者承认的和阅读全文后识别出的主要局限。",
  "why_read": "与当前兴趣或科研视野的具体联系。",
  "sections_to_read": "建议优先看的图、表和章节。",
  "reading_minutes": 6,
  "quality_score": 8.0,
  "relevance_score": 9.0,
  "innovation_score": 8.0,
  "reviewer_notes": "topic: specific_topic\ndomain: broad_domain（重量级内容必填）\n其他内部核验备注"
}
```

`full_text_read` 必须是真正的 JSON boolean `true`。若只读到摘要，不要创建审阅记录。分数范围为 0–10；阅读时间范围为 2–20 分钟。

所有新审阅都写 `topic:`。重量级候选另写 `domain:`，优先使用 `ai_robotics`、`hci_ubicomp_health`、`life_sciences`、`physical_sciences`、`environment`、`social_sciences`。领域描述研究对象和方法所在的宽领域，不由出版社或期刊名决定。

公开的总结要让没读过论文、也没看过此前对话的人看懂。审阅者完成后，只看最终渲染的文章卡片，从零理解作者研究了什么、实际做了什么、相较既有工作新在哪里、证据和边界是什么。问题仅用于发现缺口，不要求各类文章照同一顺序或填同一组字段。读不懂、指代不明、需要凭论文补出隐藏步骤的地方，重写并再读一次；能调用独立的简单模型时让它只凭卡片复述，无法调用时自己做冷读，不能声称已经让模型核验。内部 `reviewer_notes` 的完整性不能证明面向读者的文字清楚。

自 2026-11-23 起，核心兴趣、邻近领域、重量级内容还须写：`novelty_verdict: substantive|incremental|unclear` 与 `novelty_evidence: 最接近既有方法/功能 → 本文准确增量 → 证明增量有意义的对照或证据`。前三栏仅选 `substantive` 且创新分不低于 7.5 的审阅；不能因顶会/顶刊或工程复杂度跳过此判断。

本周的多光谱/光学健康动作候选另写 `implementation_role: hardware_primary|system_method|application_evaluation`。如果主贡献只是器件、制造、封装、读出或通用成像，写 `hardware_primary`；它会被下周前三栏排除。只有端到端健康、动作、康复或肌肉状态任务的实测增量才可写其他角色，并在 `focus_reason:` 给出信号→目标→验证。

若本期 `discovery-plan --date YYYY-MM-DD` 返回临时偏好，全文确认相关后可写 `focus_matches: active_id`（多个用空格分隔）和 `focus_reason: 具体关联及全文依据`。它只为有效日期和指定栏目中的论文加权；其他领域不受本周特殊偏好影响，过期后自动忽略。对光学肌肉检测须区分实际测量的形变/收缩/运动与血氧、血流等间接信号，说明验证关系，不能仅据标题匹配。

临时配置若有 `required_application_tags`，还须写 `focus_application: health|motion|muscle_motion` 中的适用值，说明测量信号、目标指标/动作和验证证据。本周修订版不再为纯制造或通用相机校色加权；旧版临时ID不能代替新版全文关联审核。健康监测不强制等于肌肉运动，但不得混淆两者。

本周另有 ICLR 2027 高分投稿的临时偏好，只能进入邻近领域且最多作为其中 1—2 篇。全文阅读并从官方 OpenReview 页面核验后，写 `focus_matches: iclr2027_high_score_2026w47`、`focus_reason:`，以及 `openreview_score_snapshot:`、`openreview_review_count:`、`openreview_score_retrieved_at:`。该快照必须说明评分尺度与阶段（如页面可见），并明确稿件仍是未定稿的投稿；非正式评论、热度或没有公开评分不能作为高分依据。

重量级候选还须写 `research_fit: direct|indirect|outside` 与 `research_connection: 具体共享的问题、方法或系统及全文依据`。只有 direct 可进入重量级栏，其他候选进入其他领域候选池。AI 新动向另写 `primary_contribution: ai_method|ai_capability|ai_application|interaction` 与 `frontier_delta: 具体AI进展及依据`；interaction 进入核心兴趣。分类解释不能只复述标签。完整判断标准见 `section-routing.md`。

AI 新动向中的原创媒体文章使用候选 `work_type: media-article`（无 DOI/arXiv ID）、真实作者/编辑署名、发布日期、媒体名及文章链接。阅读全文后才可记录 `full_text_read: true`，该值仅表示读完文章。审阅字段用于主要观点、新信息、论据和局限，不伪造科研实验；reviewer_notes 须包含 `content_type: media_article`、`peer_review_status: not_applicable`、`article_type: interview|analysis|application_report`、`primary_contribution:`（另允许 `ai_insight`）、`frontier_delta:` 与 `primary_sources:`（实际核验链接或明确未独立核验的说明）。媒体文章保留在第五栏，不转成论文。纯论文报道只作线索，仍需全文审阅底层论文。完整规则见发现 skill 的 `references/ai-frontier.md`。
