"""Synthetic regression tests; actual snapshot audit is a separate command."""
from copy import deepcopy
from datetime import date
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch, MagicMock

from engine.fixtures import (
    ARTIFACTS, DEFAULT_MANIFEST, FixtureError, build, check_bytes, decode_json,
    fetch, fixture_identity, git_blob_sha, manifest_read, parse_score,
    parse_season, source_url, summarize, write_immutable,
)


def synthetic_schedule():
    teams = ["FC Barcelona"] + [f"Fictional Club {i:02}" for i in range(19)]
    rows = []
    for round_no in range(1, 20):
        for i in range(10):
            a, b = teams[i], teams[19-i]
            for r, home, away in [(round_no, a, b), (round_no+19, b, a)]:
                rows.append({"round": f"Matchday {r}",
                             "date": "2024-08-17" if r < 20 else "2025-01-17",
                             "team1": home, "team2": away,
                             "score": {"ft": [2, 0], "ht": [1, 0]}})
        teams = teams[:1] + teams[-1:] + teams[1:-1]
    return {"name": "Spain Primera División 2024/25", "matches": rows}


class FixtureTests(unittest.TestCase):
    def setUp(self):
        self.d = synthetic_schedule()
        self.cutoff = date(2026, 12, 28)
        self.manifest = manifest_read(DEFAULT_MANIFEST)

    def parse(self):
        return parse_season(self.d, "2024-25", self.cutoff)

    def test_complete_league_and_focus(self):
        rows, diag = self.parse()
        self.assertEqual(len(rows), 380)
        self.assertEqual(summarize(rows, self.cutoff)["results_recorded_by_cutoff"], 380)
        self.assertEqual(summarize(rows, self.cutoff, "FC Barcelona")["schedule_rows"], 38)
        self.assertEqual(diag["source_score_layouts"], {"object": 380})

    def test_flat_zero_zero_is_result_not_unknown(self):
        self.d["matches"][0]["score"] = [0, 0]
        rows, diag = self.parse()
        row = next(x for x in rows if x["source_row"] == 1)
        self.assertEqual(row["full_time_score"], [0, 0])
        self.assertIsNone(row["half_time_score"])
        self.assertEqual(row["status"], "result_recorded")
        self.assertEqual(diag["source_score_layouts"]["flat"], 1)

    def test_missing_score_stays_unknown(self):
        del self.d["matches"][0]["score"]
        rows, _ = self.parse()
        self.assertEqual(summarize(rows, self.cutoff)["on_or_before_cutoff_without_result"], 1)
        target = next(x for x in rows if x["source_row"] == 1)
        self.assertIsNone(target["full_time_score"])
        self.assertIsNone(target["half_time_score"])

    def test_cutoff_masks_future_scores(self):
        self.cutoff = date(2024, 8, 17)
        rows, diag = self.parse()
        self.assertEqual(diag["source_results_masked_after_cutoff"], 190)
        self.assertEqual(summarize(rows, self.cutoff)["results_recorded_by_cutoff"], 190)
        for row in rows:
            if row["status"] == "scheduled_after_cutoff":
                self.assertIsNone(row["full_time_score"])
                self.assertIsNone(row["half_time_score"])

    def test_no_due_fixtures(self):
        self.cutoff = date(2024, 7, 1)
        rows, _ = self.parse()
        report = summarize(rows, self.cutoff)
        self.assertIsNone(report["result_coverage_of_due_schedule_pct"])
        self.assertEqual(report["result_coverage_status"], "no_due_fixtures")

    def test_identity_stable_across_date_score_order(self):
        rows, _ = self.parse()
        original = {x["fixture_id"] for x in rows}
        self.d["matches"][0]["score"] = [0, 0]
        self.d["matches"][0]["date"] = "2024-09-10"
        self.d["matches"].reverse()
        revised, _ = self.parse()
        self.assertEqual(original, {x["fixture_id"] for x in revised})
        self.assertNotEqual(fixture_identity("2024-25", "a", "b"),
                            fixture_identity("2024-25", "b", "a"))

    def test_duplicate_ordered_pair(self):
        self.d["matches"][1] = deepcopy(self.d["matches"][0])
        with self.assertRaisesRegex(FixtureError, "duplicate"):
            self.parse()

    def test_duplicate_in_round(self):
        self.d["matches"][2]["round"] = "Matchday 2"
        with self.assertRaises(FixtureError):
            self.parse()

    def test_wrong_competition(self):
        self.d["name"] = "another league"
        with self.assertRaises(FixtureError):
            self.parse()

    def test_incomplete_schedule_rejected(self):
        self.d["matches"].pop()
        with self.assertRaisesRegex(FixtureError, "380"):
            self.parse()

    def test_bad_score_cases(self):
        for score in ([True, 0], [-1, 0], [1], [0, "0"], {},
                      {"ft": [1, 0], "ht": [2, 0]}, {"other": [0, 0]}):
            with self.subTest(score=score), self.assertRaises(FixtureError):
                parse_score({"score": score}, "sample")

    def test_bad_date_time(self):
        for field, value in (("date", "2024-02-31"), ("date", "2026-01-01"),
                             ("time", "25:00"), ("time", "3:4")):
            self.d = synthetic_schedule()
            self.d["matches"][0][field] = value
            with self.subTest(field=field, value=value), self.assertRaises(FixtureError):
                self.parse()

    def test_no_fuzzy_focus(self):
        rows, _ = self.parse()
        with self.assertRaisesRegex(FixtureError, "focus team"):
            summarize(rows, self.cutoff, "Barcelona")

    def test_invalid_json(self):
        for raw in (b'{"a": 1, "a": 2}', b'{"a": NaN}', b'{broken', b'\xff'):
            with self.subTest(raw=raw), self.assertRaises(FixtureError):
                decode_json(raw)

    def test_manifest_fixed_scope(self):
        m = deepcopy(self.manifest)
        m["artifacts"]["../../oops"] = m["artifacts"].pop("LICENSE.md")
        with tempfile.TemporaryDirectory() as t:
            p = Path(t) / "m.json"
            p.write_text(json.dumps(m), encoding="utf-8")
            with self.assertRaises(FixtureError):
                manifest_read(p)

    def test_hash_mismatch(self):
        with self.assertRaisesRegex(FixtureError, "pinned manifest"):
            check_bytes(b"fake", "LICENSE.md", self.manifest)

    def test_pinned_url(self):
        self.assertIn(self.manifest["commit"], source_url(self.manifest, "LICENSE.md"))
        with self.assertRaises(FixtureError):
            source_url(self.manifest, "../something")

    def test_build_without_files_is_blocked(self):
        with tempfile.TemporaryDirectory() as t, self.assertRaisesRegex(FixtureError, "missing"):
            build(self.manifest, t, "2026-12-28")

    def test_conflicting_canonical_output_refused(self):
        with tempfile.TemporaryDirectory() as t:
            path = Path(t) / "out.json"
            write_immutable(path, b"same")
            write_immutable(path, b"same")
            with self.assertRaisesRegex(FixtureError, "conflicting output"):
                write_immutable(path, b"different")
            self.assertEqual(path.read_bytes(), b"same")

    def test_cached_files_never_overwrite_bad_bytes(self):
        with tempfile.TemporaryDirectory() as t, patch("engine.fixtures.urlopen") as opener:
            p = Path(t) / "LICENSE.md"
            p.write_bytes(b"invalid")
            with self.assertRaisesRegex(FixtureError, "do not overwrite"):
                fetch(self.manifest, t)
            opener.assert_not_called()
            self.assertEqual(p.read_bytes(), b"invalid")

    def test_fetch_verifies_before_write_and_reuses_cache(self):
        m = deepcopy(self.manifest)
        raw = b"fixture sample only"
        for artifact in ARTIFACTS:
            m["artifacts"][artifact] = {
                "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
                "git_blob_sha1": git_blob_sha(raw),
            }
        def reply(request, timeout):
            res = MagicMock()
            res.__enter__.return_value = res
            res.geturl.return_value = request.full_url
            res.read.return_value = raw
            return res
        with tempfile.TemporaryDirectory() as t, patch("engine.fixtures.urlopen", side_effect=reply) as opener:
            fetch(m, t)
            self.assertEqual(opener.call_count, 4)
            fetch(m, t)
            self.assertEqual(opener.call_count, 4)
            for artifact in ARTIFACTS:
                self.assertEqual((Path(t)/artifact).read_bytes(), raw)


if __name__ == "__main__":
    unittest.main()
