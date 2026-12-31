"""Synthetic examples only, shaped like the documented free API. No network."""
from copy import deepcopy
import json
import tempfile
from pathlib import Path
import unittest
from unittest.mock import MagicMock, patch
from urllib.error import HTTPError

from engine.fixtures import FixtureError
from engine.free_sample import (
    BASE, Client, Match, AuditStopped, ProviderReportedError, safe_reason, main, assemble, audit_match, run_live, run_offline, select_fixtures
)
from test_free_coverage import example


def envelope(endpoint, params, rows):
    return {"get": endpoint, "parameters": {k:str(v) for k,v in params.items()},
            "errors": [], "results":len(rows), "paging":{"current":1,"total":1},"response":rows}


def team(i):
    return {"id":i,"name":"Barcelona" if i==529 else f"Fictional {i}"}


def fixture(i, day, home, away):
    return {"league":{"id":140,"season":2024},"fixture":{"id":i,"date":day+"T20:00:00+00:00","status":{"short":"FT"}},
            "teams":{"home":team(home),"away":team(away)}}


def schedule():
    return envelope("fixtures",{"league":140,"season":2024,"status":"FT"},[
        fixture(1,"2024-08-18",1,529),fixture(2,"2024-09-28",529,2),
        fixture(3,"2025-05-18",529,3),fixture(4,"2025-01-02",2,3)])


def player(i, minutes=90, dribble=4, success=2):
    return {"player":{"id":i,"name":"PRIVATE PLAYER NAME"},
            "statistics":[{"games":{"minutes":minutes},"passes":{"total":30,"accuracy":23,"key":2},
                           "shots":{"total":2,"on":1},"dribbles":{"attempts":dribble,"success":success},
                           "duels":{"total":6,"won":3},"tackles":{"total":1,"interceptions":0,"blocks":0}}]}


def match_response(m):
    return envelope("fixtures/players",{"fixture":m.fixture},
                    [{"team":team(t),"players":[player(t*100+j) for j in range(1,12)]} for t in (m.home,m.away)])


def bundle():
    s=schedule()
    picks,_=select_fixtures(s)
    return s,{m.fixture:match_response(m) for m in picks}


class SampleTest(unittest.TestCase):
    def test_select_spread_and_other_club(self):
        chosen,n=select_fixtures(schedule())
        self.assertEqual([m.fixture for m in chosen],[1,3,4])
        self.assertEqual(n,4)

    def test_wrong_season(self):
        s=schedule()
        s["response"][0]["league"]["season"]=2025
        with self.assertRaises(FixtureError):select_fixtures(s)

    def test_paging_stops(self):
        s=schedule()
        s["paging"]["total"]=2
        with self.assertRaises(FixtureError):select_fixtures(s)

    def test_provider_error_stops(self):
        s=schedule();s["errors"]={"secret":"do not leak"}
        with self.assertRaises(FixtureError) as e:select_fixtures(s)
        self.assertNotIn("do not leak",str(e.exception))

    def test_duplicate_schedule(self):
        s=schedule();s["response"].append(s["response"][0]);s["results"]+=1
        with self.assertRaises(FixtureError):select_fixtures(s)

    def test_identity_guard(self):
        s=schedule();s["response"][0]["teams"]["away"]["name"]="Other"
        with self.assertRaises(FixtureError):select_fixtures(s)

    def test_does_not_publish_names_or_enable_ranking(self):
        s,rows=bundle();r=assemble(s,rows)
        self.assertEqual(r["sample_matches"],3)
        self.assertEqual(r["totals"]["positive_minutes_players"],66)
        self.assertIn("dribble_attempts",r["candidate_fields_for_manual_review"])
        self.assertNotIn("pass_accuracy_raw",r["candidate_fields_for_manual_review"])
        self.assertFalse(r["pass_accuracy_unit_verified"])
        self.assertFalse(r["real_player_rankings_enabled"])
        self.assertNotIn("PRIVATE PLAYER NAME",json.dumps(r))

    def test_missing_is_not_zero_and_zero_is_real(self):
        s,rows=bundle()
        stat=rows[1]["response"][0]["players"][0]["statistics"][0]
        stat["tackles"]["interceptions"]=None
        r=assemble(s,rows)["field_counts_among_positive_minutes"]["interceptions"]
        self.assertEqual(r["missing"],1)
        self.assertEqual(r["zero"],65)

    def test_zero_minutes_excluded(self):
        s,rows=bundle()
        stat=rows[1]["response"][0]["players"][0]["statistics"][0]
        stat["games"]["minutes"]=0
        r=assemble(s,rows)
        self.assertEqual(r["totals"]["positive_minutes_players"],65)
        self.assertEqual(r["totals"]["zero_minutes_nonzero_stat"],1)

    def test_missing_minutes_excluded(self):
        s,rows=bundle()
        stat=rows[1]["response"][0]["players"][0]["statistics"][0]
        stat["games"]["minutes"]=None
        r=assemble(s,rows)
        self.assertEqual(r["totals"]["positive_minutes_players"],65)
        self.assertEqual(r["totals"]["unknown_minutes"],1)

    def test_bool_and_negative_invalid(self):
        s,rows=bundle()
        stat=rows[1]["response"][0]["players"][0]["statistics"][0]
        stat["dribbles"]["attempts"]=True
        stat["passes"]["total"]=-1
        r=assemble(s,rows)
        self.assertEqual(r["field_counts_among_positive_minutes"]["dribble_attempts"]["invalid"],1)
        self.assertNotIn("passes",r["candidate_fields_for_manual_review"])
        self.assertNotIn("dribble_attempts",r["candidate_fields_for_manual_review"])

    def test_denominator_inconsistency(self):
        s,rows=bundle()
        stat=rows[1]["response"][0]["players"][0]["statistics"][0]
        stat["dribbles"]["success"]=5
        r=assemble(s,rows)
        self.assertEqual(r["success_denominator_checks"]["dribble_success"]["inconsistent"],1)
        self.assertNotIn("dribble_success",r["candidate_fields_for_manual_review"])

    def test_zero_exposure(self):
        s,rows=bundle()
        stat=rows[1]["response"][0]["players"][0]["statistics"][0]
        stat["dribbles"]={"attempts":0,"success":0}
        r=assemble(s,rows)
        self.assertEqual(r["success_denominator_checks"]["dribble_success"]["zero_exposure"],1)

    def test_wrong_fixture_and_team(self):
        m=select_fixtures(schedule())[0][0]
        d=match_response(m);d["parameters"]["fixture"]="99"
        with self.assertRaises(FixtureError):audit_match(d,m)
        d=match_response(m);d["response"][0]["team"]["id"]=999
        with self.assertRaises(FixtureError):audit_match(d,m)

    def test_duplicate_players(self):
        m=select_fixtures(schedule())[0][0];d=match_response(m)
        d["response"][0]["players"].append(d["response"][0]["players"][0])
        with self.assertRaises(FixtureError):audit_match(d,m)

    def test_empty_and_partial_bundle_stops(self):
        s,rows=bundle();del rows[1]
        with self.assertRaises(FixtureError):assemble(s,rows)

    def test_offline_bundle(self):
        s,rows=bundle()
        with tempfile.TemporaryDirectory() as directory:
            p=Path(directory)/"sample.json"
            p.write_text(json.dumps({"schedule":s,"samples":rows}),encoding="utf8")
            self.assertEqual(run_offline(p)["sample_matches"],3)

    def test_full_live_only_five_calls(self):
        s,rows=bundle();c=MagicMock()
        c.calls=5;c.get.side_effect=[example(),s,*[rows[i] for i in (1,3,4)]]
        r=run_live(c)
        self.assertEqual(c.get.call_count,5)
        self.assertEqual(r["sample_matches"],3)
        self.assertTrue(all("/fixtures/players?fixture=" in call.args[0] for call in c.get.call_args_list[2:]))

    def test_no_data_coverage_stops_before_schedule(self):
        d=example();d["response"][0]["seasons"][0]["coverage"]["fixtures"]["statistics_players"]=False
        c=MagicMock();c.calls=1;c.get.return_value=d
        self.assertEqual(run_live(c)["status"],"player_statistics_not_confirmed")
        self.assertEqual(c.get.call_count,1)

    def test_malformed_first_sample_stops_subsequent_calls(self):
        s,rows=bundle();c=MagicMock()
        bad=deepcopy(rows[1]);bad["response"]=[]
        c.get.side_effect=[example(),s,bad]
        with self.assertRaises(FixtureError):run_live(c)
        self.assertEqual(c.get.call_count,3)

    def test_http_error_not_retried_or_leaked(self):
        with patch("engine.free_sample.build_opener") as maker:
            c=Client("private-key");url=BASE+"/leagues?id=140&season=2024"
            maker.return_value.open.side_effect=HTTPError(url,403,"secret",{},None)
            with self.assertRaisesRegex(FixtureError,"403") as e:c.get(url)
            self.assertEqual(c.calls,1)
            self.assertNotIn("private-key",str(e.exception))
            self.assertNotIn("private-key",maker.return_value.open.call_args.args[0].full_url)

    def test_reject_unapproved_endpoint_or_sixth_request(self):
        with patch("engine.free_sample.build_opener") as maker:
            c=Client("private-key")
            with self.assertRaises(FixtureError):c.get("https://example.com")
            self.assertEqual(c.calls,0)
            c.calls=5
            with self.assertRaises(FixtureError):c.get(BASE+"/fixtures/players?fixture=1")
            maker.return_value.open.assert_not_called()


    def test_provider_auth_error_reports_stage_only(self):
        c=MagicMock()
        c.calls=1
        c.get.return_value={"errors":{"token":"SECRET_KEY_FROM_PROVIDER", "SECRET_UNKNOWN_KEY":"SECRET_VALUE"}}
        with self.assertRaises(AuditStopped) as exc:
            run_live(c)
        self.assertEqual(exc.exception.stage,"1/3 league and player-statistics coverage")
        self.assertEqual(exc.exception.calls,1)
        self.assertIn("authentication",exc.exception.reason)
        self.assertNotIn("SECRET",exc.exception.reason)
        self.assertEqual(c.get.call_count,1)

    def test_fixture_error_has_stage_and_fixed_reason(self):
        c=MagicMock()
        c.calls=2
        s=schedule()
        s["response"][0]["league"]["season"]=2025
        c.get.side_effect=[example(),s]
        with self.assertRaises(AuditStopped) as exc:
            run_live(c)
        self.assertEqual(exc.exception.stage,"2/3 completed 2024/25 La Liga fixture list")
        self.assertEqual(exc.exception.reason,"fixture outside target league-season")
        self.assertEqual(c.get.call_count,2)

    def test_player_sample_error_has_index_and_call_count(self):
        c=MagicMock()
        c.calls=3
        s,rows=bundle()
        bad=deepcopy(rows[1])
        bad["response"]=[]
        c.get.side_effect=[example(),s,bad]
        with self.assertRaises(AuditStopped) as exc:
            run_live(c)
        self.assertEqual(exc.exception.stage,"3/3 player-statistics sample 1/3")
        self.assertEqual(exc.exception.calls,3)
        self.assertEqual(exc.exception.reason,"invalid response count")

    def test_unknown_errors_never_reflected(self):
        self.assertNotIn("PRIVATE",safe_reason(FixtureError("PRIVATE_KEY")))
        self.assertNotIn("PRIVATE",safe_reason(OSError("PRIVATE_PATH")))
        self.assertNotIn("PRIVATE",safe_reason(ProviderReportedError({"PRIVATE_KEY":"PRIVATE_VALUE"})))

    def test_http_reason_is_numeric_only(self):
        self.assertIn("403",safe_reason(FixtureError("provider HTTP 403; stopped without retry")))
        self.assertNotIn("PRIVATE",safe_reason(FixtureError("provider HTTP 403; stopped without retry PRIVATE")))

    def test_hidden_input_empty_key_reports_pre_request(self):
        from contextlib import redirect_stderr
        from io import StringIO
        with patch("sys.stdin.isatty",return_value=True), patch("engine.free_sample.getpass.getpass",return_value=""), redirect_stderr(StringIO()) as stderr:
            with self.assertRaises(SystemExit) as exc:
                main(["--request","--confirm-free"])
        self.assertEqual(exc.exception.code,2)
        self.assertIn("invalid API key",stderr.getvalue())
        self.assertIn("before live requests",stderr.getvalue())

    def test_cli_diagnostic_does_not_print_secret(self):
        from contextlib import redirect_stderr
        from io import StringIO
        err=AuditStopped("1/3 league and player-statistics coverage",1,ProviderReportedError({"plan":"PRIVATE_KEY"}))
        with patch("sys.stdin.isatty",return_value=True), patch("engine.free_sample.getpass.getpass",return_value="PRIVATE_KEY"), patch("engine.free_sample.run_live",side_effect=err), redirect_stderr(StringIO()) as stderr:
            with self.assertRaises(SystemExit):
                main(["--request","--confirm-free"])
        report=stderr.getvalue()
        self.assertIn("Requests attempted: 1 / 5",report)
        self.assertIn("plan restriction",report)
        self.assertNotIn("PRIVATE_KEY",report)

if __name__=="__main__":
    unittest.main()
