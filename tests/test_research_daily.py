import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("research_daily", ROOT / "scripts" / "research_daily.py")
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


class ResearchDailyTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.db = Path(self.tempdir.name) / "test.sqlite"
        self.conn = MODULE.connect(self.db)
        self.sources = MODULE.load_config(MODULE.SOURCES_PATH)
        self.interests = MODULE.load_config(MODULE.INTERESTS_PATH)

    def tearDown(self):
        self.conn.close()
        self.tempdir.cleanup()

    def candidate(self, title="A Useful Sensing System", doi="10.1000/example", track="hci_ubicomp_sensing"):
        return {
            "title": title,
            "authors": ["Ada Researcher", "Bo Scientist"],
            "publication_year": 2026,
            "publication_date": "2026-11-01",
            "venue": "CHI",
            "work_type": "proceedings-article",
            "doi": doi,
            "source_url": f"https://doi.org/{doi}",
            "source_name": "test",
            "track": track,
            "citations": 3,
            "citation_source": "OpenAlex",
            "citation_checked_at": "2026-11-10",
        }

    def review(self, paper_id, quality=8.0):
        return {
            "paper_id": paper_id,
            "full_text_read": True,
            "full_text_url": "https://example.org/full-text",
            "access_method": "open_access",
            "read_at": "2026-11-10T08:00:00+00:00",
            "plain_language_takeaway": "这个系统把原来只能在实验室完成的感知任务带到了真实日常环境。",
            "problem": "现有方法依赖受控环境。",
            "method": "作者进行了系统构建和真实场景用户研究。",
            "contributions": ["提出新方法", "完成真实部署"],
            "delta": "过去只在实验室验证；本文首次进行长期真实部署，但设备种类仍有限。",
            "evidence": "包含基线比较和消融实验，证据总体充分。",
            "limitations": "样本来自单一地区。",
            "why_read": "与移动感知和真实部署直接相关。",
            "sections_to_read": "图 2、方法第 3 节、实验第 5 节。",
            "reading_minutes": 6,
            "quality_score": quality,
            "relevance_score": 9.0,
            "innovation_score": 8.0,
            "reviewer_notes": "domain: hci_ubicomp_health\nresearch_fit: direct\nresearch_connection: 日常感知系统的方法与验证。",
        }

    def test_doi_deduplicates(self):
        first = MODULE.upsert_candidate(self.conn, self.candidate(), self.sources)
        second_item = self.candidate(title="Changed Capitalization", doi="https://doi.org/10.1000/EXAMPLE")
        second = MODULE.upsert_candidate(self.conn, second_item, self.sources)
        self.conn.commit()
        self.assertEqual(first, second)
        self.assertEqual(self.conn.execute("SELECT COUNT(*) FROM papers").fetchone()[0], 1)

    def test_temporary_focus_dates_and_scope(self):
        focus = self.interests["temporary_focus"][0]
        iclr_focus = self.interests["temporary_focus"][1]
        next_week_focus = self.interests["temporary_focus"][2]
        self.assertEqual(MODULE.active_temporary_focus(self.interests, "2026-11-15"), [])
        self.assertEqual(MODULE.active_temporary_focus(self.interests, "2026-11-16"), [focus, iclr_focus])
        self.assertEqual(MODULE.active_temporary_focus(self.interests, "2026-11-22"), [focus, iclr_focus])
        self.assertEqual(MODULE.active_temporary_focus(self.interests, "2026-11-23"), [next_week_focus])
        self.assertEqual(MODULE.active_temporary_focus(self.interests, "2026-11-30"), [])
        for i, track in enumerate(["hci_ubicomp_sensing", "serendipity"]):
            pid = MODULE.upsert_candidate(self.conn, self.candidate(doi=f"10.1000/focus{i}", track=track), self.sources)
            review = self.review(pid)
            review["reviewer_notes"] += f"\nfocus_matches: {focus['id']}\nfocus_application: muscle_motion\nfocus_reason: 全文验证了多波段光学检测肌肉形变。"
            MODULE.save_review(self.conn, review)
        core, other = MODULE.eligible_rows(self.conn, self.interests)
        self.assertAlmostEqual(MODULE.candidate_score(core, self.interests, "2026-11-16") - MODULE.candidate_score(core, self.interests, "2026-11-23"), focus["ranking_bonus"])
        self.assertEqual(MODULE.candidate_score(other, self.interests, "2026-11-16"), MODULE.candidate_score(other, self.interests, "2026-11-23"))

    def test_iclr_temporary_focus_only_bonuses_adjacent_review(self):
        focus = self.interests["temporary_focus"][1]
        for i, track in enumerate(["ai_vision", "hci_ubicomp_sensing"]):
            pid = MODULE.upsert_candidate(self.conn, self.candidate(doi=f"10.1000/iclr{i}", track=track), self.sources)
            review = self.review(pid)
            review["reviewer_notes"] += (
                f"\nfocus_matches: {focus['id']}"
                "\nfocus_reason: OpenReview 页面显示两份正式评审，平均 7/10。"
                "\nopenreview_score_snapshot: mean 7/10"
                "\nopenreview_review_count: 2"
                "\nopenreview_score_retrieved_at: 2026-11-16"
            )
            MODULE.save_review(self.conn, review)
        adjacent, core = MODULE.eligible_rows(self.conn, self.interests)
        self.assertAlmostEqual(MODULE.candidate_score(adjacent, self.interests, "2026-11-16") - MODULE.candidate_score(adjacent, self.interests, "2026-11-23"), focus["ranking_bonus"])
        self.assertEqual(MODULE.candidate_score(core, self.interests, "2026-11-16"), MODULE.candidate_score(core, self.interests, "2026-11-23"))

    def test_focus_prioritizes_reviewed_paper_only_during_active_week(self):
        focus = self.interests["temporary_focus"][0]
        for i in range(2):
            pid = MODULE.upsert_candidate(self.conn, self.candidate(title=f"Candidate {i}", doi=f"10.1000/focusrank{i}"), self.sources)
            review = self.review(pid)
            review["reviewer_notes"] += (f"\ntopic: distinct_{i}"
                                         "\nnovelty_verdict: substantive"
                                         "\nnovelty_evidence: 与固定基线相比改变了测量机制并完成对照验证。")
            review["relevance_score"] = 9.5 if i == 0 else 9.0
            if i == 1:
                review["reviewer_notes"] += f"\nfocus_matches: {focus['id']}\nfocus_application: muscle_motion\nfocus_reason: 肌肉收缩的光学信号及对照验证。"
            MODULE.save_review(self.conn, review)
        rows = MODULE.eligible_rows(self.conn, self.interests)
        self.assertEqual(MODULE.select_rows(rows, self.interests, "2026-11-16")[0][1]["title"], "Candidate 1")
        self.assertEqual(MODULE.select_rows(rows, self.interests, "2026-11-23")[0][1]["title"], "Candidate 0")
        tagged = dict(rows[1])
        tagged["reviewer_notes"] = f"focus_matches: {focus['id']}"
        self.assertEqual(MODULE.candidate_score(tagged, self.interests, "2026-11-16"), MODULE.candidate_score(tagged, self.interests, "2026-11-23"))
        for application in ["", "manufacturing", "camera_color_correction"]:
            tagged["reviewer_notes"] = f"focus_matches: {focus['id']}\nfocus_application: {application}\nfocus_reason: 多光谱器件制造或相机校色。"
            self.assertEqual(MODULE.candidate_score(tagged, self.interests, "2026-11-16"), MODULE.candidate_score(tagged, self.interests, "2026-11-23"))
        tagged["reviewer_notes"] = "focus_matches: optical_sensing_2026w47\nfocus_application: health\nfocus_reason: 旧版宽泛标注。"
        self.assertEqual(MODULE.candidate_score(tagged, self.interests, "2026-11-16"), MODULE.candidate_score(tagged, self.interests, "2026-11-23"))

    def test_next_week_gate_rejects_incremental_and_hardware_primary_reviews(self):
        next_week_focus = self.interests["temporary_focus"][2]
        candidates = [("substantive", "system_method"), ("incremental", "system_method"),
                      ("substantive", "hardware_primary")]
        for i, (verdict, implementation) in enumerate(candidates):
            pid = MODULE.upsert_candidate(self.conn, self.candidate(title=f"Gate {i}", doi=f"10.1000/gate{i}"), self.sources)
            review = self.review(pid)
            review["reviewer_notes"] += (
                f"\ntopic: gate_{i}\nnovelty_verdict: {verdict}"
                "\nnovelty_evidence: 与主要既有系统对照，端到端动作测量的误差和任务结果均有验证。"
                f"\nfocus_matches: {next_week_focus['id']}\nfocus_application: motion"
                f"\nimplementation_role: {implementation}\nfocus_reason: 光学信号映射到动作并以对照实验验证。"
            )
            MODULE.save_review(self.conn, review)
        selected = MODULE.select_rows(MODULE.eligible_rows(self.conn, self.interests), self.interests, "2026-11-23")
        self.assertEqual([row["title"] for _, row in selected], ["Gate 0"])

    def test_discovery_resumes_source_without_duplicate_annotations(self):
        pid = MODULE.upsert_candidate(self.conn, self.candidate(), self.sources)
        payload = {"sources": [{"source_key": "chi:2026", "url": "https://example.org/list",
                                "cursor": "page2", "complete": False}],
                   "decisions": [{"paper_id": pid, "source_key": "chi:2026", "topic": "interaction",
                                  "status": "defer", "reason": "Check later", "retry_after": "2026-11-20"}]}
        MODULE.save_discovery(self.conn, payload)
        MODULE.save_discovery(self.conn, payload)
        self.assertEqual(self.conn.execute("SELECT COUNT(*) FROM discovery_decisions").fetchone()[0], 1)
        self.assertEqual(self.conn.execute("SELECT cursor FROM discovery_sources").fetchone()[0], "page2")
        payload["sources"][0].update(cursor="", complete=True)
        payload["decisions"][0].update(status="shortlist", reason="Read next", retry_after=None)
        MODULE.save_discovery(self.conn, payload)
        self.assertEqual(self.conn.execute("SELECT complete FROM discovery_sources").fetchone()[0], 1)
        self.assertEqual(self.conn.execute("SELECT status FROM discovery_decisions").fetchone()[0], "shortlist")
        # Initial screening must never make an article eligible without a full-text review.
        self.assertEqual(MODULE.eligible_rows(self.conn, self.interests), [])

    def test_discovery_invalid_batch_rolls_back(self):
        self.conn.commit()
        with self.assertRaises(ValueError):
            with self.conn:
                MODULE.save_discovery(self.conn, {
                    "sources": [{"source_key": "new", "url": "https://example.org", "complete": False}],
                    "decisions": [{"paper_id": "unknown"}],
                })
        self.assertEqual(self.conn.execute("SELECT COUNT(*) FROM discovery_sources").fetchone()[0], 0)

    def test_default_keyword_collector_stops_before_network_access(self):
        with self.assertRaisesRegex(ValueError, "catalog-first"):
            MODULE.command_collect(SimpleNamespace(allow_keyword_fallback=False))

    def test_minimum_sections_reserved_before_extras_and_topics_diverse(self):
        for i, (track, topic) in enumerate([
            ("hci_ubicomp_sensing", "rf"), ("hci_ubicomp_sensing", "rf"),
            ("hci_ubicomp_sensing", "interaction"), ("hci_ubicomp_sensing", "accessibility"),
            ("digital_health", "clinical"), ("digital_health", "health_ai"),
            ("broad_impact", "physics"), ("broad_impact", "biology"),
            ("serendipity", "ecology"),
        ]):
            pid = MODULE.upsert_candidate(self.conn, self.candidate(title=f"Paper {i}", doi=f"10.1000/{i}", track=track), self.sources)
            review = self.review(pid)
            review["reviewer_notes"] += f"\ntopic: {topic}"
            review["reading_minutes"] = 3
            MODULE.save_review(self.conn, review)
        selected = MODULE.select_rows(MODULE.eligible_rows(self.conn, self.interests), self.interests)
        self.assertEqual([r for r, _ in selected], ["core", "core", "adjacent", "adjacent", "heavyweight", "heavyweight", "serendipity"])
        self.assertEqual(len({MODULE.topic_family(row) for _, row in selected}), 7)

    def test_heavyweight_minimum_prefers_ai_and_human_domain_pair(self):
        candidates = [
            ("AI Systems", "ai_one", "ai_robotics", 10.0),
            ("Robot Learning", "ai_two", "ai_robotics", 9.5),
            ("Digital Health Interaction", "health_one", "hci_ubicomp_health", 8.0),
        ]
        for i, (title, topic, domain, relevance) in enumerate(candidates):
            pid = MODULE.upsert_candidate(
                self.conn,
                self.candidate(title=title, doi=f"10.1000/heavy{i}", track="broad_impact"),
                self.sources,
            )
            review = self.review(pid)
            review.update(relevance_score=relevance, reviewer_notes=f"topic: {topic}\ndomain: {domain}\nresearch_fit: direct\nresearch_connection: 与交互式健康系统或AI方法直接相关。")
            MODULE.save_review(self.conn, review)
        selected = MODULE.select_rows(MODULE.eligible_rows(self.conn, self.interests), self.interests)
        heavyweight = [row for role, row in selected if role == "heavyweight"]
        self.assertGreaterEqual(len(heavyweight), 2)
        self.assertEqual(
            {MODULE.heavyweight_domain(row) for row in heavyweight[:2]},
            {"ai_robotics", "hci_ubicomp_health"},
        )
        self.assertNotIn("Robot Learning", {row["title"] for row in heavyweight[:2]})

    def test_empty_sections_remain_visible(self):
        page = MODULE.render_site_archive_page([], "2026-11-11", self.interests)
        for role in MODULE.BRIEF_ROLES:
            self.assertIn(f'id="{role}"', page)

    def test_frontier_requires_status_and_version_and_remains_full_text_gated(self):
        pid = MODULE.upsert_candidate(self.conn, self.candidate(track="ai_frontier"), self.sources)
        review = self.review(pid)
        with self.assertRaisesRegex(ValueError, "peer_review_status"):
            MODULE.save_review(self.conn, review)
        review["reviewer_notes"] = "topic: agent_workflow\npeer_review_status: unreviewed\nversion: v2, 2026-11-10\nprimary_contribution: ai_method\nfrontier_delta: 新的代理执行方法及基准验证。"
        review["full_text_read"] = False
        with self.assertRaisesRegex(ValueError, "abstract-only"):
            MODULE.save_review(self.conn, review)
        review["full_text_read"] = True
        MODULE.save_review(self.conn, review)
        selected = MODULE.select_rows(MODULE.eligible_rows(self.conn, self.interests), self.interests)
        self.assertEqual([role for role, _ in selected], ["ai_frontier"])
        page = MODULE.render_site_archive_page(selected, "2026-11-12", self.interests)
        markdown = MODULE.render_brief(selected, "2026-11-12", self.interests)
        for output in (page, markdown):
            self.assertIn("尚未经同行评审", output)
            self.assertIn("v2, 2026-11-10", output)

    def test_frontier_after_original_minimums_and_within_time_budget(self):
        tracks = ["hci_ubicomp_sensing", "hci_ubicomp_sensing", "digital_health",
                  "robotics_hri", "broad_impact", "broad_impact", "serendipity",
                  "ai_frontier", "hci_ubicomp_sensing"]
        for i, track in enumerate(tracks):
            pid = MODULE.upsert_candidate(self.conn, self.candidate(title=f"Item {i}", doi=f"10.1000/order{i}", track=track), self.sources)
            review = self.review(pid)
            review.update(reading_minutes=5, relevance_score=10-i/10,
                          reviewer_notes=f"topic: topic_{i}\npeer_review_status: unreviewed\nversion: v1\nprimary_contribution: ai_method\nfrontier_delta: 新的执行方法及验证。\ndomain: hci_ubicomp_health\nresearch_fit: direct\nresearch_connection: 直接研究日常感知系统。")
            MODULE.save_review(self.conn, review)
        selected = MODULE.select_rows(MODULE.eligible_rows(self.conn, self.interests), self.interests)
        self.assertEqual([role for role, _ in selected], ["core","core","adjacent","adjacent","heavyweight","heavyweight","serendipity","ai_frontier"])
        self.assertGreater(sum(row["reading_minutes"] for _, row in selected), 35)
        self.assertEqual(sum(role == "ai_frontier" for role, _ in selected), 1)

    def test_original_media_review_is_labeled_and_full_text_gated(self):
        candidate = self.candidate(title="A substantial AI interview", track="ai_frontier")
        candidate.update(doi=None, work_type="media-article", venue="机器之心",
                         source_url="https://www.jiqizhixin.com/articles/example")
        pid = MODULE.upsert_candidate(self.conn, candidate, self.sources)
        review = self.review(pid)
        with self.assertRaisesRegex(ValueError, "Media review requires"):
            MODULE.save_review(self.conn, review)
        review["reviewer_notes"] = "content_type: media_article\npeer_review_status: not_applicable\narticle_type: interview\nprimary_contribution: ai_insight\nfrontier_delta: 原创访谈对AI能力边界的具体论证。\nprimary_sources: https://example.org/original-interview\ntopic: ai_limits"
        review["full_text_read"] = False
        with self.assertRaisesRegex(ValueError, "abstract-only"):
            MODULE.save_review(self.conn, review)
        review["full_text_read"] = True
        MODULE.save_review(self.conn, review)
        selected = MODULE.select_rows(MODULE.eligible_rows(self.conn, self.interests), self.interests)
        self.assertEqual([role for role, _ in selected], ["ai_frontier"])
        for output in (MODULE.render_brief(selected, "2099-01-01", self.interests),
                       MODULE.render_site_archive_page(selected, "2099-01-01", self.interests)):
            self.assertIn("媒体文章", output)
            self.assertIn("非学术论文", output)
            self.assertIn("主要观点或新信息", output)
            self.assertNotIn("尚未经同行评审", output)
            self.assertNotIn("来自方法、结果、讨论与局限部分的全文核验", output)

    def test_media_identity_ignores_tracking_and_cannot_borrow_paper_doi(self):
        candidate = self.candidate(track="ai_frontier")
        candidate["work_type"] = "media-article"
        with self.assertRaisesRegex(ValueError, "must not borrow"):
            MODULE.upsert_candidate(self.conn, candidate, self.sources)
        candidate.update(doi=None, source_url="https://mp.weixin.qq.com/s?__biz=abc&mid=100&idx=1&scene=2#rd")
        first = MODULE.upsert_candidate(self.conn, candidate, self.sources)
        candidate.update(title="Edited headline", source_url="https://mp.weixin.qq.com/s?idx=1&mid=100&__biz=abc&scene=3#wechat")
        second = MODULE.upsert_candidate(self.conn, candidate, self.sources)
        self.assertEqual(first, second)

    def test_clinical_and_ecology_do_not_fill_heavyweight_by_brand(self):
        for i, fit in enumerate(["indirect", "outside"]):
            candidate = self.candidate(title=f"Nature clinical/ecology {i}", doi=f"10.1000/fit{i}", track="broad_impact")
            candidate["venue"] = "Nature"
            pid = MODULE.upsert_candidate(self.conn, candidate, self.sources)
            review = self.review(pid)
            review["reviewer_notes"] = f"topic: topic_{i}\ndomain: hci_ubicomp_health\nresearch_fit: {fit}\nresearch_connection: 临床健康但没有日常交互或感知研究。"
            MODULE.save_review(self.conn, review)
        selected = MODULE.select_rows(MODULE.eligible_rows(self.conn, self.interests), self.interests)
        self.assertEqual([role for role, _ in selected], ["serendipity"])

    def test_two_ai_heavyweights_cannot_replace_human_lane(self):
        for i in range(2):
            pid = MODULE.upsert_candidate(self.conn, self.candidate(title=f"AI {i}", doi=f"10.1000/ai{i}", track="broad_impact"), self.sources)
            review = self.review(pid)
            review["reviewer_notes"] = f"topic: ai_{i}\ndomain: ai_robotics\nresearch_fit: direct\nresearch_connection: AI方法。"
            MODULE.save_review(self.conn, review)
        selected = MODULE.select_rows(MODULE.eligible_rows(self.conn, self.interests), self.interests)
        self.assertEqual(sum(role == "heavyweight" for role, _ in selected), 1)

    def test_frontier_interaction_routes_to_core(self):
        pid = MODULE.upsert_candidate(self.conn, self.candidate(track="ai_frontier"), self.sources)
        review = self.review(pid)
        review["reviewer_notes"] = "peer_review_status: unreviewed\nversion: v1\nprimary_contribution: interaction\nfrontier_delta: 用户如何核验AI信息的新交互。"
        MODULE.save_review(self.conn, review)
        selected = MODULE.select_rows(MODULE.eligible_rows(self.conn, self.interests), self.interests)
        self.assertEqual([role for role, _ in selected], ["core"])

    def test_future_ai_frontier_accepts_media_but_not_preprints(self):
        manuscript = self.candidate(title="Fresh AI idea", doi="10.1000/frontier-only", track="ai_frontier")
        manuscript["work_type"] = "preprint"
        manuscript_id = MODULE.upsert_candidate(self.conn, manuscript, self.sources)
        manuscript_review = self.review(manuscript_id)
        manuscript_review["reviewer_notes"] += "\npeer_review_status: unreviewed\nversion: v1\nprimary_contribution: ai_method\nfrontier_delta: 新方法与实验。"
        MODULE.save_review(self.conn, manuscript_review)
        media = self.candidate(title="Original AI interview", doi=None, track="ai_frontier")
        media.update(work_type="media-article", venue="机器之心", source_url="https://www.jiqizhixin.com/articles/original")
        media_id = MODULE.upsert_candidate(self.conn, media, self.sources)
        media_review = self.review(media_id)
        media_review["reviewer_notes"] = "topic: ai_interview\ncontent_type: media_article\npeer_review_status: not_applicable\narticle_type: interview\nprimary_contribution: ai_insight\nfrontier_delta: 原创观点及论据。\nprimary_sources: 原始访谈"
        MODULE.save_review(self.conn, media_review)
        selected = MODULE.select_rows(MODULE.eligible_rows(self.conn, self.interests), self.interests, "2026-11-30")
        self.assertEqual([(role, row["title"]) for role, row in selected], [("ai_frontier", "Original AI interview")])

    def test_pending_supplement_uses_feedback_hooks_without_full_review_claim(self):
        item = dict(paper_id="p_pending", title="Pending Robot", authors=["A"],
                    venue="Nature Machine Intelligence", publication_date="2026-11-13",
                    doi="10.1000/pending", takeaway="**测试** <script>alert(1)</script>",
                    why_read="连接机构", mechanism="拉索", delta="新的连接方式", evidence="重复三次",
                    limitations="尚无长期验证", reading_path="图2", pending="缺少关键附录")
        page = MODULE.render_site_archive_page([], "2099-01-01", self.interests, [item])
        self.assertIn('class="paper" id="paper-p_pending"', page)
        self.assertIn('class="paper-main"', page)
        self.assertIn('<h3>Pending Robot</h3>', page)
        self.assertIn('feedback.js', page)
        self.assertIn("核验未完成", page)
        self.assertNotIn("来自方法、结果、讨论与局限部分的全文核验", page)
        self.assertNotIn("**测试**", page)
        self.assertNotIn("<script>alert", page)
        self.assertIn("0 PAPERS", page)

    def test_abstract_only_review_is_rejected(self):
        paper_id = MODULE.upsert_candidate(self.conn, self.candidate(), self.sources)
        review = self.review(paper_id)
        review["full_text_read"] = False
        with self.assertRaisesRegex(ValueError, "abstract-only reviews are forbidden"):
            MODULE.save_review(self.conn, review)

    def test_low_quality_is_not_selected(self):
        paper_id = MODULE.upsert_candidate(self.conn, self.candidate(), self.sources)
        MODULE.save_review(self.conn, self.review(paper_id, quality=5.0))
        self.conn.commit()
        rows = MODULE.eligible_rows(self.conn, self.interests)
        self.assertEqual(rows, [])

    def test_future_dated_discovery_record_is_rejected(self):
        candidate = self.candidate()
        candidate["publication_date"] = "2027-01-01"
        self.assertFalse(
            MODULE.passes_discovery_prefilter(
                candidate, self.sources, self.interests, MODULE.dt.date(2026, 11, 10)
            )
        )

    def test_search_noise_is_rejected_before_review(self):
        candidate = self.candidate(
            title="Language Teaching Strategies",
            doi="10.1000/noise",
            track="robotics_hri",
        )
        candidate["venue"] = "Unknown Outlet"
        candidate["abstract"] = "A classroom study of grammar instruction."
        self.assertFalse(
            MODULE.passes_discovery_prefilter(
                candidate, self.sources, self.interests, MODULE.dt.date(2026, 11, 10)
            )
        )

    def test_committed_recommendation_never_returns(self):
        paper_id = MODULE.upsert_candidate(self.conn, self.candidate(), self.sources)
        MODULE.save_review(self.conn, self.review(paper_id))
        self.conn.execute(
            "INSERT INTO recommendations VALUES (?, ?, ?, ?, ?)",
            ("2026-11-10", paper_id, "core", 1, MODULE.now_iso()),
        )
        self.conn.commit()
        self.assertEqual(MODULE.eligible_rows(self.conn, self.interests), [])

    def test_same_date_rerun_preserves_existing_brief(self):
        paper_id = MODULE.upsert_candidate(self.conn, self.candidate(), self.sources)
        MODULE.save_review(self.conn, self.review(paper_id))
        self.conn.execute(
            "INSERT INTO recommendations VALUES (?, ?, ?, ?, ?)",
            ("2026-11-10", paper_id, "core", 1, MODULE.now_iso()),
        )
        self.conn.commit()
        output = Path(self.tempdir.name) / "2026-11-10.md"
        output.write_text("original edition", encoding="utf-8")

        MODULE.command_generate(
            SimpleNamespace(db=self.db, date="2026-11-10", output=output, commit=True)
        )

        self.assertEqual(output.read_text(encoding="utf-8"), "original edition")
        self.assertEqual(
            self.conn.execute("SELECT COUNT(*) FROM recommendations WHERE brief_date = ?", ("2026-11-10",)).fetchone()[0],
            1,
        )

    def test_export_site_keeps_existing_dated_page(self):
        paper_id = MODULE.upsert_candidate(self.conn, self.candidate(), self.sources)
        MODULE.save_review(self.conn, self.review(paper_id))
        self.conn.execute(
            "INSERT INTO recommendations VALUES (?, ?, ?, ?, ?)",
            ("2026-11-10", paper_id, "core", 1, MODULE.now_iso()),
        )
        self.conn.commit()
        site_dist = Path(self.tempdir.name) / "dist"
        target = site_dist / "archive" / "2026-11-10" / "index.html"
        target.parent.mkdir(parents=True)
        target.write_text("immutable edition", encoding="utf-8")

        MODULE.command_export_site(
            SimpleNamespace(db=self.db, date="2026-11-10", site_dist=site_dist, replace=False)
        )

        self.assertEqual(target.read_text(encoding="utf-8"), "immutable edition")
        self.assertTrue((site_dist / "archive" / "index.html").exists())


if __name__ == "__main__":
    unittest.main()

