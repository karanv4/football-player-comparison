"""APEX private field-semantics check: at most four free API calls, no raw storage."""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
import getpass
import json
from pathlib import Path
import re
import sys
import warnings

from engine.fixtures import FixtureError
from engine.free_coverage import inspect_coverage
from engine.free_sample import (
    BASE, LEAGUE, SEASON, Client, Match, AuditStopped, audit_match,
    check_provider_errors, envelope, obj, positive, safe_reason, select_fixtures,
)

MAX_REQUESTS = 4
LEAGUE_URL = BASE + "/leagues?id=140&season=2024"
SCHEDULE_URL = BASE + "/fixtures?league=140&season=2024&status=FT"
REPORT_DIR = Path("data/apex-private/reports")


class SemanticClient(Client):
    """Only league/schedule + two individually selected fixture bundles."""
    max_requests = MAX_REQUESTS

    def allowed(self, url):
        return url in (LEAGUE_URL, SCHEDULE_URL) or bool(
            re.fullmatch(re.escape(BASE) + r"/fixtures\?id=[1-9][0-9]*", url))


def kind(raw):
    if raw is None:
        return "null"
    if type(raw) is int and raw >= 0:
        return "integer"
    if isinstance(raw, str) and re.fullmatch(r"[0-9]{1,6}", raw):
        return "digit_string"
    if isinstance(raw, str) and re.fullmatch(r"[0-9]{1,3}(?:\.[0-9]{1,4})?%", raw):
        return "percent_string"
    return "other"


def integer(raw):
    return int(raw) if kind(raw) in ("integer", "digit_string") else None


def numeric_percent(raw):
    if kind(raw) == "percent_string":
        n = float(raw[:-1])
    else:
        n = integer(raw)
    return n if n is not None and 0 <= n <= 100 else None


def team_map(rows, match):
    if not isinstance(rows, list) or len(rows) != 2:
        raise FixtureError("two team records required")
    mapped = {}
    for row in rows:
        row = obj(row, "team record")
        tid = positive(obj(row.get("team"), "team").get("id"), "team")
        if tid not in (match.home, match.away) or tid in mapped:
            raise FixtureError("team scope mismatch")
        mapped[tid] = row
    return mapped


def ids(rows):
    if not isinstance(rows, list):
        raise FixtureError("invalid lineup roster")
    result = set()
    for row in rows:
        i = positive(obj(obj(row, "lineup row").get("player"), "player").get("id"), "player")
        if i in result:
            raise FixtureError("duplicate lineup player")
        result.add(i)
    return result


def participants(lineup, events, tid):
    """Cross-check lineup/event coverage, without relying on event pair orientation."""
    starters, bench = ids(lineup.get("startXI")), ids(lineup.get("substitutes"))
    if len(starters) != 11 or starters & bench:
        raise FixtureError("invalid lineup membership")
    roster = starters | bench
    expected = set(starters)
    count = 0
    if not isinstance(events, list):
        raise FixtureError("invalid event list")
    for event in events:
        event = obj(event, "event")
        if event.get("type") != "subst":
            continue
        team = positive(obj(event.get("team"), "team").get("id"), "team")
        if team != tid:
            continue
        a = positive(obj(event.get("player"), "player").get("id"), "player")
        b = positive(obj(event.get("assist"), "player").get("id"), "player")
        if a == b or {a, b} - roster:
            raise FixtureError("substitution roster mismatch")
        expected.update((a, b))
        count += 1
    # This is within-provider corroboration, not proof events were complete.
    return roster, expected, count


def team_statistics(row):
    stats = row.get("statistics")
    if not isinstance(stats, list) or not stats:
        raise FixtureError("missing team statistics")
    result = {}
    for item in stats:
        item = obj(item, "team statistic")
        key = item.get("type")
        if not isinstance(key, str) or key in result:
            raise FixtureError("invalid or duplicate team statistic")
        result[key] = item.get("value")
    return result


def get_value(stat, group, key):
    return obj(stat.get(group) or {}, "statistic group").get(key)


def reconcile_count(values, total, roster_ok):
    # Compare observed sums only. Equality with nulls is suggestive of zero
    # encoding for this sample, never a global null-to-zero rule.
    parsed = [integer(v) for v in values]
    observed = [v for v in parsed if v is not None]
    invalid = sum(v is not None and p is None for v, p in zip(values, parsed))
    nulls = sum(v is None for v in values)
    t = integer(total)
    status = "unresolved"
    if roster_ok and t is not None and not invalid and observed:
        if sum(observed) == t:
            status = "sum_matches_with_nulls" if nulls else "complete_sum_matches"
        else:
            status = "sum_mismatch"
    return {"observed_rows": len(observed), "null_rows": nulls,
            "invalid_rows": invalid, "status": status}


def pass_semantics(stats, totals, roster_ok):
    attempts = [get_value(s, "passes", "total") for s in stats]
    raw = [get_value(s, "passes", "accuracy") for s in stats]
    parsed = [integer(v) for v in raw]
    denominator = [integer(v) for v in attempts]
    representations = dict(Counter(kind(v) for v in raw))
    result = {"representations": representations, "count_candidate_matches": False,
              "percentage_candidate_matches_with_rounding": False, "status": "unresolved"}
    passes, completed = integer(totals.get("Total passes")), integer(totals.get("Passes accurate"))
    if (not roster_ok or not stats or passes is None or completed is None or completed > passes
            or not all(n is not None for n in denominator) or sum(denominator) != passes
            or not passes):
        return result
    if all(n is not None and n <= d for n,d in zip(parsed,denominator)):
        result["count_candidate_matches"] = sum(parsed) == completed
    # Percentage hypothesis: integer/explicit percent values, tolerate rounding
    # per player by up to one percentage point, not arbitrary mismatches.
    percentages = [numeric_percent(v) for v in raw]
    if all(n is not None for n in percentages):
        estimated = sum(p*d/100 for p,d in zip(percentages,denominator))
        result["percentage_candidate_matches_with_rounding"] = abs(estimated-completed) <= passes/100
    count_match = result["count_candidate_matches"]
    percent_match = result["percentage_candidate_matches_with_rounding"]
    if count_match and not percent_match:
        result["status"] = "count_supported_in_sample"
    elif percent_match and not count_match:
        result["status"] = "percentage_supported_in_sample"
    elif count_match and percent_match:
        result["status"] = "ambiguous_both_hypotheses"
    return result


def inspect_team(player_row, lineup, events, team_stats, tid):
    roster, expected, substitutions = participants(lineup, events, tid)
    positive_ids, unknown, zero, invalid = set(), set(), set(), set()
    stats = []
    all_ids = set()
    for row in player_row["players"]:
        ident = row["player"]["id"]
        if ident in all_ids:
            raise FixtureError("duplicate player")
        all_ids.add(ident)
        s = row["statistics"][0]
        minutes = get_value(s, "games", "minutes")
        if type(minutes) is int and 0 < minutes <= 130:
            positive_ids.add(ident)
            stats.append(s)
        elif minutes is None:
            unknown.add(ident)
        elif type(minutes) is int and minutes == 0:
            zero.add(ident)
        else:
            invalid.add(ident)
    roster_ok = (positive_ids == expected and not (all_ids - roster)
                 and not invalid and not ((unknown | zero) & expected))
    total = team_statistics(team_stats)
    return {
        "participation": {"positive_minute_rows": len(positive_ids),
                          "unknown_minute_rows": len(unknown),
                          "zero_minute_rows": len(zero),
                          "invalid_minute_rows": len(invalid),
                          "substitution_events": substitutions,
                          "unknown_minutes_on_unused_bench": len(unknown & (roster-expected)),
                          "unmatched_expected_participants": len(expected-positive_ids),
                          "unexplained_positive_minute_rows": len(positive_ids-expected),
                          "lineup_and_events_match_sample": roster_ok},
        "team_count_checks": {
            label: reconcile_count([get_value(s, group, key) for s in stats], total.get(team_label), roster_ok)
            for label,group,key,team_label in (
                ("passes","passes","total","Total passes"),
                ("shots","shots","total","Total Shots"),
                ("shots_on_target","shots","on","Shots on Goal"))
        },
        "pass_accuracy": pass_semantics(stats,total,roster_ok),
    }


def inspect_bundle(document, match: Match):
    rows = envelope(document, "fixtures", {"id":match.fixture})
    if len(rows) != 1:
        raise FixtureError("single fixture bundle required")
    row = rows[0]
    f = obj(row.get("fixture"),"fixture")
    league = obj(row.get("league"),"league")
    teams = obj(row.get("teams"),"teams")
    if (type(f.get("id")) is not int or f["id"] != match.fixture
            or type(league.get("id")) is not int or league["id"] != LEAGUE
            or type(league.get("season")) is not int or league["season"] != SEASON
            or obj(f.get("status"),"status").get("short") != "FT"
            or not isinstance(f.get("date"),str) or f["date"][:10] != match.day.isoformat()
            or positive(obj(teams.get("home"),"team").get("id"),"team") != match.home
            or positive(obj(teams.get("away"),"team").get("id"),"team") != match.away):
        raise FixtureError("fixture bundle identity mismatch")
    players = row.get("players")
    if not isinstance(players,list):
        raise FixtureError("embedded player statistics missing")
    # Reuse prior validated match/row structure before doing new diagnostics.
    audit_match({"get":"fixtures/players","parameters":{"fixture":match.fixture},
                 "paging":{"current":1,"total":1},"results":len(players),
                 "response":players,"errors":[]},match)
    pmap = team_map(players,match)
    lmap = team_map(row.get("lineups"), match)
    smap = team_map(row.get("statistics"), match)
    events = row.get("events")
    if not isinstance(events, list):
        raise FixtureError("embedded events missing")
    for event in events:
        e = obj(event,"event")
        if positive(obj(e.get("team"),"team").get("id"),"team") not in pmap:
            raise FixtureError("event team mismatch")
    return {"teams": [inspect_team(pmap[t],lmap[t],events,smap[t],t) for t in (match.home,match.away)]}


def run_live(client):
    stage = "league coverage"
    try:
        coverage = inspect_coverage(check_provider_errors(client.get(LEAGUE_URL)))
        needed = ("events","lineups","statistics_fixtures","statistics_players")
        if not all(coverage.get("fixtures",{}).get(field) is True for field in needed):
            raise FixtureError("required bundled coverage not confirmed")
        stage = "completed 2024/25 La Liga schedule"
        picks,_ = select_fixtures(check_provider_errors(client.get(SCHEDULE_URL)))
        reports = []
        for i, match in enumerate((picks[0],picks[2]),1):
            stage = f"match bundle {i}/2"
            report = inspect_bundle(check_provider_errors(client.get(BASE+f"/fixtures?id={match.fixture}")),match)
            reports.append({"sample": i, "barcelona_match": i==1, **report})
        statuses = [t["pass_accuracy"]["status"] for r in reports for t in r["teams"]]
        return {"status":"semantic_sample_review_required","league":LEAGUE,"season":SEASON,
                "requests":client.calls,"samples":reports,
                "pass_accuracy_cross_sample_hypothesis": statuses[0] if len(set(statuses))==1 else "mixed_or_unresolved",
                "independent_source_verified":False,"nulls_imputed":False,
                "source_admitted":False,"real_player_rankings_enabled":False,
                "next":"Review the cross-checks and retention permissions before admitting any field. No inference of tactical DNA."}
    except (FixtureError,OSError,EOFError,KeyboardInterrupt) as exc:
        raise AuditStopped(stage,client.calls,exc) from None


def save_report(result, folder=REPORT_DIR):
    """Explicit opt-in only. The report has no raw records, IDs or names."""
    folder.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-%f")
    filename = folder / ("APEX-Semantic-Report-"+stamp+".json")
    with filename.open("x",encoding="utf-8") as file:
        file.write(json.dumps(result,indent=2,allow_nan=False)+"\n")
    return filename


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--confirm-free",action="store_true")
    parser.add_argument("--save-report",action="store_true",help="Only if local retention of the aggregate diagnostic is permitted.")
    args = parser.parse_args(argv)
    try:
        if not args.confirm_free:
            raise FixtureError("confirm free plan, quota and permitted use first")
        if not sys.stdin.isatty():
            raise FixtureError("use an interactive local terminal for hidden key entry")
        with warnings.catch_warnings():
            warnings.simplefilter("error",getpass.GetPassWarning)
            secret = getpass.getpass("API key (hidden, not saved): ")
        result = run_live(SemanticClient(secret))
    except AuditStopped as exc:
        parser.exit(2,f"Semantic audit stopped at: {exc.stage}\nRequests attempted: {exc.calls} / {MAX_REQUESTS}\nReason: {exc.reason}\nNo automatic retry, key or raw response saved.\n")
    except (FixtureError,OSError,EOFError,KeyboardInterrupt,getpass.GetPassWarning) as exc:
        parser.exit(2,f"Semantic audit stopped: {safe_reason(exc)}\nNo automatic retry, key or raw response saved.\n")
    print(json.dumps(result,indent=2,allow_nan=False))
    if args.save_report:
        try:
            path = save_report(result)
            print("\nReport saved to:",path)
        except OSError:
            print("\nReport could not be saved. No additional requests were made.")
    print("Source is not admitted; no player rankings were generated.")


if __name__=="__main__":
    main()
