# Editorial policy

## Full-text evidence

A paper is eligible only after directly inspecting the complete paper. At minimum, inspect the problem framing, related-work positioning, method, datasets or study design, main results, ablations or qualitative evidence, discussion, limitations, and any appendix needed to evaluate a central claim.

Legitimate access order:

1. Publisher or official conference open-access page.
2. Author-hosted manuscript, institutional repository, arXiv, PubMed Central, or another lawful open version.
3. User-authorized institutional or publisher account in the browser.

If access still fails, exclude the paper for the day. Ask the user for login/authorization only when needed; never request credentials in chat and never circumvent a paywall. Do not download the PDF unless the user asks.

## Quality gate

Score quality from 0 to 10. A paper below the configured threshold is ineligible even when topically relevant. Judge:

- Whether the research question matters and is clearly scoped.
- Whether the method answers that question.
- Whether comparisons, baselines, ablations, sample size, statistics, and real-world evaluation are credible for the claim.
- Whether novelty is substantive rather than a renamed component or a small benchmark gain.
- Whether limitations and generalizability are handled honestly.

Venue reputation is a prior, not proof of quality. A preprint may qualify only when unusually strong and clearly labeled as not peer reviewed. Random exploration uses the same gate.

For 核心兴趣、邻近领域 and 重量级内容, additionally write a novelty verdict in the internal review: `substantive`, `incremental` or `unclear`. It must identify the closest relevant baseline/precedent, what exact capability/measurement/mechanism changes, and evidence that the difference matters. An incremental or unclear verdict is not eligible for those three sections even if the venue is strong. Hardware, fabrication, package, circuit or material work is not automatically innovative just because it is technically difficult; it requires an end-to-end task change and comparative validation to count as substantive for this reader.

For every recommended item, including 其他领域 and AI 新动向, write a reader-facing innovation judgement with one concrete reason. Distinguish a new idea or capability from a reasonable pipeline assembled from existing components; do not equate technical complexity, venue prestige, or accuracy gains with conceptual novelty. If the closest prior work is not established, say the judgement is uncertain instead of guessing. The label and reason must appear directly on the public card, outside the collapsed reading notes.

For original media articles in AI 新动向, judge substantive information/insight, clear attribution, traceable sources, factual accuracy, novelty relative to familiar discussion and acknowledged uncertainty at the same quality threshold. Do not invent scientific experiments or a measured benefit to fill the schema: contributions means main viewpoints/new information, method means argument/reporting approach and delta means what the perspective or application adds. Research-reporting articles remain leads for full-paper review. Read the media route in the discovery skill's `references/ai-frontier.md` before recommending a standalone article.

## Plain-language standard

The first sentence must be understandable to an educated reader outside the subfield. Prefer a concrete before/after contrast:

> 以前需要把传感器贴在身上；这项工作用房间里的普通 Wi-Fi 信号完成同一件事，但目前只在少量房间里验证过。

Avoid empty phrases such as “提出了新颖框架”“取得显著提升”“具有重要意义”. Explain what the system actually does, what assumption changed, and where it may fail.

## Delta and evidence

Write the delta as: prior approach → limitation → exact change → measured benefit → cost or remaining gap. Verify the prior-work claim against the paper's related work and at least one primary neighboring work when the claim is central.

Distinguish:

- What the authors claim.
- What the experiment directly demonstrates.
- What is a plausible but untested implication.

Never turn an association into causation or a laboratory result into a deployment claim.

