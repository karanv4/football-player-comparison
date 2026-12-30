"""Invented response bundles only. Never contact the provider."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import MagicMock,patch

from engine.fixtures import FixtureError
from engine.free_sample import BASE, AuditStopped, Client, select_fixtures
from engine.semantic_probe import (
    SemanticClient, inspect_bundle, kind, run_live, save_report, reconcile_count, pass_semantics
)
from test_free_sample import envelope, fixture, schedule, team, player, match_response
from test_free_coverage import example


def coverage():
    c=example()
    c["response"][0]["seasons"][0]["coverage"]["fixtures"].update(
        events=True, statistics_fixtures=True)
    return c


def make_bundle(m, encoding="count"):
    row=fixture(m.fixture,m.day.isoformat(),m.home,m.away)
    row["players"]=match_response(m)["response"]
    row["lineups"]=[]
    row["statistics"]=[]
    row["events"]=[]
    for pteam in row["players"]:
        tid=pteam["team"]["id"]
        pteam["players"].append(player(tid*100+12,minutes=None))
        pteam["players"].append(player(tid*100+13,minutes=20))
        # All 11 starters plus a used bench player; one unused.
        row["lineups"].append({"team":team(tid),
            "startXI":[{"player":{"id":tid*100+j}} for j in range(1,12)],
            "substitutes":[{"player":{"id":tid*100+j}} for j in (12,13)]})
        row["events"].append({"team":team(tid),"type":"subst",
            "player":{"id":tid*100+1},"assist":{"id":tid*100+13}})
        for j,p in enumerate(pteam["players"]):
            s=p["statistics"][0]
            if j==11:
                s["passes"]={"total":None,"accuracy":None,"key":None}
                s["shots"]={"total":None,"on":None}
                continue
            s["passes"]["accuracy"]="23" if encoding=="count" else "77%"
            # Null shot count could be omitted zero.
            if j==0:
                s["shots"]={"total":None,"on":None}
        row["statistics"].append({"team":team(tid),"statistics":[
            {"type":"Total passes","value":360},{"type":"Passes accurate","value":276},
            {"type":"Total Shots","value":22},{"type":"Shots on Goal","value":11}]})
    return envelope("fixtures",{"id":m.fixture},[row])


class SemanticTest(unittest.TestCase):
    def setUp(self):
        self.picks=select_fixtures(schedule())[0]
        self.match=self.picks[0]

    def test_count_hypothesis_digit_strings(self):
        r=inspect_bundle(make_bundle(self.match),self.match)
        for t in r["teams"]:
            self.assertEqual(t["pass_accuracy"]["status"],"count_supported_in_sample")
            self.assertEqual(t["pass_accuracy"]["representations"],{"digit_string":12})
            self.assertEqual(t["team_count_checks"]["shots"]["status"],"sum_matches_with_nulls")
            self.assertEqual(t["team_count_checks"]["passes"]["status"],"complete_sum_matches")
            self.assertEqual(t["participation"]["unknown_minutes_on_unused_bench"],1)
            self.assertTrue(t["participation"]["lineup_and_events_match_sample"])

    def test_percentage_hypothesis_explicit_marker(self):
        r=inspect_bundle(make_bundle(self.match,"percent"),self.match)
        self.assertEqual(r["teams"][0]["pass_accuracy"]["status"],"percentage_supported_in_sample")

    def test_mismatch_no_semantics_claim(self):
        d=make_bundle(self.match)
        d["response"][0]["statistics"][0]["statistics"][0]["value"]=999
        r=inspect_bundle(d,self.match)["teams"][0]
        self.assertEqual(r["pass_accuracy"]["status"],"unresolved")
        self.assertEqual(r["team_count_checks"]["passes"]["status"],"sum_mismatch")

    def test_incomplete_substitutions_prevents_inference(self):
        d=make_bundle(self.match);d["response"][0]["events"]=[]
        r=inspect_bundle(d,self.match)["teams"][0]
        self.assertFalse(r["participation"]["lineup_and_events_match_sample"])
        self.assertEqual(r["pass_accuracy"]["status"],"unresolved")

    def test_missing_starter_minutes_not_unused(self):
        d=make_bundle(self.match)
        d["response"][0]["players"][0]["players"][0]["statistics"][0]["games"]["minutes"]=None
        r=inspect_bundle(d,self.match)["teams"][0]["participation"]
        self.assertEqual(r["unmatched_expected_participants"],1)
        self.assertEqual(r["unknown_minutes_on_unused_bench"],1)
        self.assertFalse(r["lineup_and_events_match_sample"])

    def test_reject_wrong_fixture_team(self):
        d=make_bundle(self.match)
        d["response"][0]["fixture"]["id"]=99
        with self.assertRaises(FixtureError):inspect_bundle(d,self.match)

    def test_reject_duplicate_team_stats(self):
        d=make_bundle(self.match)
        d["response"][0]["statistics"][0]["statistics"].append(
            {"type":"Total passes","value":10})
        with self.assertRaises(FixtureError):inspect_bundle(d,self.match)

    def test_nulls_never_become_numbers(self):
        self.assertEqual(reconcile_count([None,2],3,True)["status"],"sum_mismatch")
        self.assertEqual(reconcile_count([None,None],0,True)["status"],"unresolved")
        self.assertEqual(reconcile_count([True,3],3,True)["status"],"unresolved")
        self.assertEqual(kind(True),"other")

    def test_ambiguous_hypotheses_remain_ambiguous(self):
        # 100 attempts at an accuracy value of 70: count and percent coincide.
        s=[{"passes":{"total":100,"accuracy":"70"}}]
        r=pass_semantics(s,{"Total passes":100,"Passes accurate":70},True)
        self.assertEqual(r["status"],"ambiguous_both_hypotheses")

    def test_exact_four_calls_not_admitted_and_report_no_identifiers(self):
        c=MagicMock();c.calls=4
        c.get.side_effect=[coverage(),schedule(),make_bundle(self.picks[0]),make_bundle(self.picks[2])]
        r=run_live(c)
        self.assertEqual(c.get.call_count,4)
        self.assertEqual(r["pass_accuracy_cross_sample_hypothesis"],"count_supported_in_sample")
        self.assertFalse(r["source_admitted"])
        self.assertFalse(r["independent_source_verified"])
        self.assertFalse(r["nulls_imputed"])
        self.assertFalse(r["real_player_rankings_enabled"])
        encoded=json.dumps(r)
        self.assertNotIn("PRIVATE PLAYER NAME",encoded)
        self.assertNotIn("fixture_id",encoded)
        self.assertNotIn("player_id",encoded)
        with tempfile.TemporaryDirectory() as tmp:
            path=save_report(r,Path(tmp))
            self.assertTrue(path.name.startswith("APEX-Semantic-Report-"))
            self.assertEqual(json.loads(path.read_text()),r)
            self.assertNotEqual(save_report(r,Path(tmp)),path)

    def test_unconfirmed_coverage_stops(self):
        c=MagicMock();c.calls=1;c.get.return_value=example()
        with self.assertRaises(AuditStopped):run_live(c)
        self.assertEqual(c.get.call_count,1)

    def test_first_bad_bundle_stops(self):
        c=MagicMock();c.calls=3
        c.get.side_effect=[coverage(),schedule(),{"errors":{"token":"SECRET"}}]
        with self.assertRaises(AuditStopped) as e:run_live(c)
        self.assertEqual(c.get.call_count,3)
        self.assertNotIn("SECRET",e.exception.reason)

    def test_scope_isolated_and_bounded(self):
        with patch("engine.free_sample.build_opener") as maker:
            c=SemanticClient("private")
            self.assertTrue(c.allowed(BASE+"/fixtures?id=1"))
            self.assertFalse(c.allowed(BASE+"/fixtures/players?fixture=1"))
            self.assertFalse(c.allowed(BASE+"/fixtures?id=1&other=2"))
            self.assertFalse(Client("private").allowed(BASE+"/fixtures?id=1"))
            c.calls=4
            with self.assertRaises(FixtureError):c.get(BASE+"/fixtures?id=1")
            maker.return_value.open.assert_not_called()


if __name__=="__main__":
    unittest.main()
