"""Contract and regression tests for the first event-data research baseline."""
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from engine.research import (
    DataError, FEATURES, build_profiles, compare, eligible, formation_appearances,
    fit_reference, rank, index, quantile, write_json,
)
from engine.research_demo import fictional_source


class ResearchTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = fictional_source()
        cls.artifact = build_profiles(*cls.raw, synthetic=True)
        cls.profiles = cls.artifact["profiles"]
        cls.ref = cls.artifact["reference"]
        cls.a = next(p for p in cls.profiles if p["player_id"] == 2)
        cls.b = next(p for p in cls.profiles if p["player_id"] == 13)

    def test_complete_fixture_pipeline(self):
        r = self.artifact
        self.assertTrue(r["synthetic"])
        self.assertEqual(r["validation"], "fixture-only")
        self.assertEqual(r["quality"]["accepted_matches"], 6)
        self.assertEqual(r["quality"]["source_event_rows"], r["quality"]["assigned_event_rows"])
        self.assertEqual(len(r["profiles"]), 22)
        self.assertEqual(self.ref["eligible_count"], 20)
        self.assertEqual(self.ref["status"], "provisional")

    def test_count_ratio_provenance(self):
        self.assertEqual(self.a["minutes_nominal"], 540)
        f = self.a["features"]["passes_per90"]
        self.assertEqual(f["denominator"], 540)
        self.assertEqual(f["numerator"], 6 * 2 * 20)
        self.assertEqual(f["value"], 40)
        self.assertEqual(len(self.a["match_ids"]), 6)
        self.assertNotEqual(self.a["features"]["pass_accuracy_pct"]["value"],
                            self.b["features"]["pass_accuracy_pct"]["value"])

    def test_style_independent_from_accuracy_and_role(self):
        c = deepcopy(self.a)
        c["features"]["pass_accuracy_pct"]["value"] = 1
        c.update(nominal_role="FWD", team="Other fictional club")
        self.assertEqual(compare(self.a, c, self.ref)["distance"], 0)
        self.assertEqual(compare(self.a, self.b, self.ref)["distance"], 0)

    def test_rank_excludes_self_and_same_player_other_spell(self):
        c = deepcopy(self.a)
        c["profile_id"] = "another-spell"
        results = rank(self.a, [*self.profiles, c], self.ref)
        self.assertEqual(results[0]["profile_id"], self.b["profile_id"])
        self.assertNotIn(c["profile_id"], [r["profile_id"] for r in results])
        self.assertNotIn(self.a["profile_id"], [r["profile_id"] for r in results])

    def test_symmetry_and_contributions(self):
        other = self.profiles[6]
        ab, ba = compare(self.a, other, self.ref), compare(other, self.a, self.ref)
        self.assertEqual(ab["distance"], ba["distance"])
        self.assertAlmostEqual(sum(p["contribution"] for p in ab["contributions"]), ab["distance"])
        groups = {}
        for spec in self.ref["features"].values():
            groups[spec["group"]] = groups.get(spec["group"], 0) + spec["weight"]
        self.assertEqual(len(groups), 5)
        for w in groups.values():
            self.assertAlmostEqual(w, .2)

    def test_unavailable_not_zero(self):
        c = deepcopy(self.a)
        c["features"]["pass_start_wide_pct"]["status"] = "incomplete_evidence"
        c["features"]["pass_start_wide_pct"]["value"] = None
        self.assertFalse(eligible(c))
        self.assertEqual(compare(c, self.b, self.ref)["status"], "unavailable")
        self.assertEqual(rank(c, self.profiles, self.ref), [])

    def test_goalkeepers_separate(self):
        keeper = self.profiles[0]
        self.assertEqual(keeper["family"], "goalkeeper")
        self.assertFalse(eligible(keeper))
        self.assertEqual(compare(keeper, self.a, self.ref)["status"], "unavailable")

    def test_constant_reference_abstains(self):
        p = [deepcopy(self.a), deepcopy(self.b)]
        ref = fit_reference(p)
        self.assertEqual(ref["status"], "insufficient_reference")
        self.assertEqual(compare(self.a, self.b, ref)["status"], "unavailable")

    def test_reference_fingerprint_deterministic(self):
        self.assertEqual(fit_reference(list(reversed(self.profiles)))["id"], self.ref["id"])
        self.assertAlmostEqual(quantile([1, 2, 3, 4], .25), 1.75)

    def test_duplicate_event_rejected(self):
        m, e, p, t = self.raw
        with self.assertRaises(DataError):
            build_profiles(m, [*e, e[0]], p, t, synthetic=True)

    def test_invalid_unknown_event_match_rejected(self):
        m, e, p, t = self.raw
        wrong = dict(e[0], id=9999999, matchId=50000)
        with self.assertRaises(DataError):
            build_profiles(m, [*e, wrong], p, t, synthetic=True)

    def test_partial_match_quarantines_minutes_and_events(self):
        m, e, p, t = self.raw
        only_first_half = [ev for ev in e if ev["matchId"] != 1001 or ev["matchPeriod"] == "1H"]
        a = build_profiles(m, only_first_half, p, t, synthetic=True)
        self.assertEqual(a["quality"]["quarantined_matches"], 1)
        self.assertEqual(a["quality"]["accepted_matches"], 5)
        self.assertEqual(next(p for p in a["profiles"] if p["player_id"] == 2)["minutes_nominal"], 450)

    def test_unknown_nonzero_actor_quarantines(self):
        m, e, p, t = self.raw
        bad = dict(e[0], id=9999999, playerId=999999)
        a = build_profiles(m, [*e, bad], p, t, synthetic=True)
        self.assertEqual(a["quality"]["quarantined_matches"], 1)

    def test_missing_locations_do_not_become_zero(self):
        m, e, p, t = self.raw
        changed = [dict(ev, positions=[]) if ev["playerId"] == 2 and ev["eventId"] == 8 else ev for ev in e]
        a = build_profiles(m, changed, p, t, synthetic=True)
        feature = next(p for p in a["profiles"] if p["player_id"] == 2)["features"]["pass_start_wide_pct"]
        self.assertEqual(feature["status"], "incomplete_evidence")
        self.assertIsNone(feature["value"])

    def test_substitution_exposure_and_dismissal(self):
        m, e, p, t = self.raw
        match = deepcopy(m[0])
        fm = match["teamsData"]["100"]["formation"]
        fm["bench"] = [{"playerId": 99, "redCards": 0}]
        fm["substitutions"] = [{"playerOut": 2, "playerIn": 99, "minute": 60}]
        fm["lineup"][3]["redCards"] = 1
        app, exc = formation_appearances(match, index([*p, {"wyId": 99}], "wyId"), index(t, "wyId"))
        mins = {i.player_id: i.nominal_minutes for i in app if (i.team_id, i.player_id) not in exc}
        self.assertEqual(mins[2], 60)
        self.assertEqual(mins[99], 30)
        self.assertIn((100, 4), exc)

    def test_missing_substitution_record_does_not_impute_minutes(self):
        m, e, p, t = self.raw
        match = deepcopy(m[0])
        del match["teamsData"]["100"]["formation"]["substitutions"]
        with self.assertRaises(DataError):
            formation_appearances(match, index(p, "wyId"), index(t, "wyId"))

    def test_unknown_pass_subtypes_do_not_impute_zero_crosses(self):
        m, e, p, t = self.raw
        changed = [dict(ev, subEventId=999) if ev["playerId"] == 2 and ev["eventId"] == 8 else ev for ev in e]
        a = build_profiles(m, changed, p, t, synthetic=True)
        features = next(p for p in a["profiles"] if p["player_id"] == 2)["features"]
        self.assertEqual(features["cross_share_pct"]["status"], "incomplete_evidence")
        self.assertIsNone(features["cross_share_pct"]["value"])
        self.assertEqual(features["passes_per90"]["value"], 40)

    def test_no_raw_assumption_from_fictional_samples(self):
        with self.assertRaises(DataError):
            build_profiles(*self.raw, synthetic=False)

    def test_output_never_overwrites(self):
        with TemporaryDirectory() as d:
            path = Path(d) / "result.json"
            write_json(path, {"example": 1})
            with self.assertRaises(DataError):
                write_json(path, {"example": 2})
            self.assertIn("1", path.read_text())

    def test_definitions_no_execution_in_style(self):
        defs = {f.key: f for f in FEATURES}
        self.assertFalse(defs["pass_accuracy_pct"].style)
        self.assertEqual(defs["attacking_duels_per90"].label, "Ground attacking duels / 90")


if __name__ == "__main__":
    unittest.main()
