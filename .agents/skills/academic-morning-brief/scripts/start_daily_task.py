#!/usr/bin/env python3
"""Spawn one daily ResearchDaily Phase A conversation inside the ResearchDaily project folder."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
from pathlib import Path
import urllib.request
from zoneinfo import ZoneInfo

PROJECT_ROOT = Path(__file__).resolve().parents[4]
RESEARCH_DAILY_PROJECT_ID = "75c67ce1-4218-4f1e-bcb5-27e591566553"
TIMEZONE = "Europe/London"


def call_conversation_service(method: str, payload: dict) -> dict:
    ls_addr = os.environ["ANTIGRAVITY_LS_ADDRESS"]
    csrf = os.environ["ANTIGRAVITY_CSRF_TOKEN"]
    req = urllib.request.Request(
        f"http://{ls_addr}/product.v1.ConversationService/{method}",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Connect-Protocol-Version": "1",
            "x-antigravity-csrf-token": csrf,
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.load(resp)


def build_daily_prompt(edition_date: str) -> str:
    return f"""请在工作目录 `{PROJECT_ROOT}` 中独立完成 `{edition_date}`（`Europe/London` 时区）的 ResearchDaily **Phase A（每日数据搜索、全文核验审阅、冷读修订与内容包交接）** 任务。

### 执行步骤与硬性规范
1. **规则与状态检查（必读）**：
   - 先完整阅读 `AGENT_HANDOFF.md`、`ANTIGRAVITY_CODEX_HANDOFF.md`，以及 `.agents/skills/academic-morning-brief/SKILL.md`、`.agents/skills/literature-discovery/SKILL.md`、`.agents/skills/personal-paper-reading/SKILL.md` 及其 `references/` 下的全部规则文件（`editorial-policy.md`、`review-schema.md`、`section-routing.md`、`handoff.md`、`ai-frontier.md`）。
   - 若 `data/handoff/{edition_date}.json` 已处于 `content_ready`、`render_in_progress`、`publish_pending` 或 `published`，则直接汇报幂等跳过并结束；否则先创建初始 `data/handoff/{edition_date}.json` 与 `data/handoff/latest.json`（`status: "in_progress"`）。
   - 运行只读检查：
     - `python3 scripts/research_daily.py init`
     - `python3 scripts/reading_preferences.py profile`
     - `python3 scripts/research_daily.py discovery-plan --date {edition_date}`
     - `python3 scripts/research_daily.py list-candidates --limit 40`

2. **按保守规则处理阅读偏好与线上反馈（严禁把近期单篇反馈当成每日筛选新规）**：
   - **仅应用已生效偏好**：以 `python3 scripts/reading_preferences.py profile` 返回的 `active` 条目为准，并严格限制在其 `scope` 内应用（未经跨至少 4 篇论文、3 个主题、3 个阅读日期外加更晚第 5 篇留出验证并通过 `decide ... active` 审核的候选假设，绝不用于改变早报选题或写法）。
   - **日常早报对线上反馈只做轻量留痕，不做即兴规则改写**：如 `data/handoff/feedback-latest.json` 有新增条目，仅读取用户本人的前导评语（忽略粘贴的大段 AI 助手回答，助手文本不构成偏好证据），在 `data/run-{edition_date}.json` 中客观记录已读 ID、开放信号与不确定性（`learned_preferences_promoted: false`）。单篇正负评价属条目级反馈，不得据此临时增删学科标签、改动权重或收窄当日发现范围；跨多日累积后的记录导入（`ingest`/`observe`/`inspect`）按 `personal-paper-reading` 技能独立、低频审慎执行，无需每天处理。

3. **五栏独立目录发现、去重与全文 HTML 阅读**：
   - 目标配额：`核心兴趣 2 + 邻近领域 2（跨不同子领域）+ 重量级内容 2（Nature/Science 家族，显式覆盖 ai_robotics 与 hci_ubicomp_health 两条直接相关 lane，research_fit: direct）+ 其他领域 1（独立学科轮换）+ AI 新动向 1（media_only：核查机器之心、量子位、新智元最近 30 天窗口，选已读全文的原创深度分析/访谈/实质应用报道，非单篇论文编译）= 8 篇`（质量或访问不足时宁缺毋滥，如实说明缺口）。
   - 严查 `recommendations` 全量历史账本（DOI、arXiv ID 与规范化标题别名）保证零重复推荐，并与近七期轮换 `topic`。
   - 使用 `browser` 子代理（传 `Model: "flash"`）阅读完整 HTML 正文、方法、结果、消融、局限与支撑核心论点的附录；严禁下载/保存 PDF，严禁绕过或点击任何验证码/Cloudflare/付费墙；核对宿主 `BROWSER_HOST_FACTS` 后再采信访问证据。

4. **预览渲染与全新上下文独立冷读（严禁越界）**：
   - 录入 `record-review` 后，必须带 `--output` 运行：`python3 scripts/research_daily.py generate --date {edition_date} --output data/handoff/{edition_date}/preview.md`。
   - **严禁**运行 `--commit`，**严禁**创建或修改 `briefs/` 与 `sites/research-daily/` 下的任何文件，保留工作树其他改动。
   - 调用独立 `research` 子代理（`Model: "flash"`，全新上下文，严格限制仅读取 `data/handoff/{edition_date}/preview.md` 单一文件）对全部公开卡片做盲复述与挑刺诊断；消除全部术语悬空、指代不清、数字打架或逻辑跳步后重新渲染 `preview.md`。

5. **打包 `content_ready` 并通知 Codex**：
   - 写出 `data/handoff/{edition_date}/{{candidates.json,discovery.json,reviews.json,content-summary.json,preview.md}}`（并同步备份至 `data/candidates-{edition_date}.json`、`data/discovery/{edition_date}.json`、`data/reviews/{edition_date}.json`）及独占的 `data/run-{edition_date}.json`。
   - 计算 5 个 `content_artifacts` 的 SHA-256，更新 `data/handoff/{edition_date}.json`（`status: "content_ready"`）与 `data/handoff/latest.json`。
   - 在 `ANTIGRAVITY_CODEX_HANDOFF.md` 第 7.2 节末尾追加带 UTC 时间戳的 `{edition_date} content_ready` 交接通知，并在回复末尾给出可直接复制发给 Codex 执行 Phase B 上线的一句话指令。"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--date", help="Edition date YYYY-MM-DD (defaults to today in Europe/London)")
    parser.add_argument("--project-id", default=os.environ.get("ANTIGRAVITY_PROJECT_ID") or RESEARCH_DAILY_PROJECT_ID)
    parser.add_argument("--force", action="store_true", help="Allow Sunday or manual re-trigger")
    parser.add_argument("--dry-run", action="store_true", help="Check idempotency without creating conversation")
    args = parser.parse_args()

    london_today = dt.datetime.now(ZoneInfo(TIMEZONE)).date()
    day = dt.date.fromisoformat(args.date) if args.date else london_today
    edition_date = day.isoformat()
    title = f"每日学术早报 · {edition_date}"

    if day.weekday() == 6 and not args.force and not args.date:
        print(json.dumps({"action": "skipped_sunday", "edition_date": edition_date}, ensure_ascii=False))
        return

    paused_path = PROJECT_ROOT / "data" / "handoff" / "paused-dates.json"
    if paused_path.exists() and not args.force:
        paused_entries = json.loads(paused_path.read_text(encoding="utf-8")).get("paused_dates", [])
        for entry in paused_entries:
            if entry.get("date") == edition_date:
                print(json.dumps({
                    "action": "skipped_paused_date",
                    "edition_date": edition_date,
                    "reason": entry.get("reason", "paused_by_user"),
                }, ensure_ascii=False))
                return

    handoff_file = PROJECT_ROOT / "data" / "handoff" / f"{edition_date}.json"
    if handoff_file.exists() and not args.force:
        state = json.loads(handoff_file.read_text(encoding="utf-8")).get("status")
        if state in {"paused_by_user", "in_progress", "content_ready", "render_in_progress", "publish_in_progress", "publish_pending", "published"}:
            print(json.dumps({"action": "skipped_existing_handoff", "edition_date": edition_date, "status": state}, ensure_ascii=False))
            return

    existing = call_conversation_service("ListConversations", {"projectId": args.project_id, "pageSize": 30})
    for conv in existing.get("conversations", []):
        conv_title = (conv.get("annotations") or {}).get("title", "")
        tags = (conv.get("metadata") or {}).get("tags") or []
        if (conv_title == title or edition_date in tags) and not args.force:
            print(json.dumps({
                "action": "reused_existing_conversation",
                "edition_date": edition_date,
                "conversation_id": conv.get("id"),
                "title": conv_title,
                "run_state": (conv.get("state") or {}).get("runState"),
            }, ensure_ascii=False))
            return

    if args.dry_run:
        print(json.dumps({"action": "would_create", "edition_date": edition_date, "project_id": args.project_id, "title": title}, ensure_ascii=False))
        return

    created = call_conversation_service("CreateConversation", {
        "projectId": args.project_id,
        "title": title,
        "model": "pro",
        "tags": ["research-daily", "daily-brief", edition_date],
        "prompt": [{"text": build_daily_prompt(edition_date)}],
    })
    conv = created.get("conversation", {})
    print(json.dumps({
        "action": "created",
        "edition_date": edition_date,
        "project_id": args.project_id,
        "conversation_id": conv.get("id"),
        "title": title,
        "run_state": (conv.get("state") or {}).get("runState"),
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
