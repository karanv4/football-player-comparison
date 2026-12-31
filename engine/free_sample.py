"""Private, bounded API-Football 2024/25 La Liga player-statistics source audit.

No player rankings, storage of raw provider responses, paid endpoint fallbacks,
or keys in files/arguments. Inspect only after the owner has confirmed the free
plan, quota and permitted private research use. Python 3.10+, standard library.
"""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from datetime import date
import getpass
import json
from pathlib import Path
import re
import warnings
from urllib.error import HTTPError, URLError
from urllib.request import Request, build_opener

from engine.fixtures import FixtureError, MAX_BYTES, decode_json, require_date
from engine.free_coverage import inspect_coverage, NoRedirect

BASE = "https://v3.football.api-sports.io"
LEAGUE = 140
SEASON = 2024
BARCELONA = 529   # Must also match returned provider label; never a cross-provider ID.
MAX_REQUESTS = 5
FIELDS = (
    ("minutes", "games", "minutes"),
    ("passes", "passes", "total"),
    ("pass_accuracy_raw", "passes", "accuracy"),
    ("key_passes", "passes", "key"),
    ("shots", "shots", "total"),
    ("shots_on_target", "shots", "on"),
    ("dribble_attempts", "dribbles", "attempts"),
    ("dribble_success", "dribbles", "success"),
    ("duel_attempts", "duels", "total"),
    ("duel_wins", "duels", "won"),
    ("tackles", "tackles", "total"),
    ("interceptions", "tackles", "interceptions"),
    ("blocks", "tackles", "blocks"),
)
# API examples/coverage cannot establish whether accuracy is a count or a %.
# Preserve numeric type coverage only. No pass-completion computation.
COUNT_PAIRS = (
    ("key_passes", "passes"),
    ("shots_on_target", "shots"),
    ("dribble_success", "dribble_attempts"),
    ("duel_wins", "duel_attempts"),
)
FORBIDDEN_INFERENCE = (
    "close control", "two-footedness", "spatial positioning", "pressing",
    "progressive passing/carrying", "aerial ability", "scanning", "sprint speed",
    "innate ability", "manager fit", "player rankings",
)


def obj(value, label):
    if not isinstance(value, dict):
        raise FixtureError(f"invalid {label} object")
    return value


def positive(value, label):
    if type(value) is not int or value <= 0:
        raise FixtureError(f"invalid {label} identifier")
    return value


def envelope(document, expected_get, params):
    d = obj(document, "provider response")
    if d.get("errors"):
        raise FixtureError("provider error; stopped (no raw response printed)")
    if d.get("get") != expected_get:
        raise FixtureError("unexpected endpoint response")
    returned = obj(d.get("parameters"), "response parameters")
    for key, expected in params.items():
        raw = returned.get(key)
        if type(raw) not in (str, int) or str(raw) != str(expected):
            raise FixtureError("response does not match requested scope")
    paging = obj(d.get("paging"), "paging")
    if type(paging.get("current")) is not int or type(paging.get("total")) is not int:
        raise FixtureError("invalid pagination")
    # No hidden requests to other pages. A partial response is not a sample.
    if paging["current"] != 1 or paging["total"] != 1:
        raise FixtureError("unexpected pagination; bounded audit stopped")
    rows = d.get("response")
    if not isinstance(rows, list) or type(d.get("results")) is not int or d["results"] != len(rows):
        raise FixtureError("invalid response count")
    if any(not isinstance(row, dict) for row in rows):
        raise FixtureError("invalid response row")
    return rows


@dataclass(frozen=True)
class Match:
    fixture: int
    day: date
    home: int
    away: int


def select_fixtures(document):
    """Select early/late Barça matches in different home/away settings and
    one non-Barça midseason match, entirely from the verified schedule response.
    No hard-coded fixture IDs, no fuzzy joins.
    """
    rows = envelope(document, "fixtures", {"league": LEAGUE, "season": SEASON, "status": "FT"})
    matches, seen, teams = [], set(), {}
    for row in rows:
        league = obj(row.get("league"), "league")
        if type(league.get("id")) is not int or league["id"] != LEAGUE or type(league.get("season")) is not int or league["season"] != SEASON:
            raise FixtureError("fixture outside target league-season")
        fixture = obj(row.get("fixture"), "fixture")
        i = positive(fixture.get("id"), "fixture")
        if i in seen:
            raise FixtureError("duplicate schedule fixture")
        seen.add(i)
        if obj(fixture.get("status"), "status").get("short") != "FT":
            raise FixtureError("non-completed fixture in FT response")
        stamp = fixture.get("date")
        if not isinstance(stamp, str) or len(stamp) < 10:
            raise FixtureError("invalid fixture date")
        day = require_date(stamp[:10], "fixture date")
        if not date(2024, 7, 1) <= day <= date(2025, 6, 30):
            raise FixtureError("fixture date outside 2024/25")
        ids = []
        for side in ("home", "away"):
            team = obj(obj(row.get("teams"), "teams").get(side), "team")
            tid = positive(team.get("id"), "team")
            name = team.get("name")
            if not isinstance(name, str) or not name.strip():
                raise FixtureError("invalid team label")
            if tid in teams and teams[tid] != name:
                raise FixtureError("inconsistent provider team label")
            teams[tid] = name
            ids.append(tid)
        if ids[0] == ids[1]:
            raise FixtureError("duplicate fixture team")
        matches.append(Match(i, day, *ids))
    if teams.get(BARCELONA) not in ("Barcelona", "FC Barcelona"):
        raise FixtureError("Barcelona provider identity unconfirmed")
    home = sorted((m for m in matches if m.home == BARCELONA), key=lambda m: (m.day, m.fixture))
    away = sorted((m for m in matches if m.away == BARCELONA), key=lambda m: (m.day, m.fixture))
    other = sorted((m for m in matches if BARCELONA not in (m.home, m.away)), key=lambda m: (m.day, m.fixture))
    if not home or not away or not other:
        raise FixtureError("not enough diverse completed fixtures")
    return [away[0], home[-1], other[len(other)//2]], len(matches)


def audit_match(document, match):
    rows = envelope(document, "fixtures/players", {"fixture": match.fixture})
    if len(rows) != 2:
        raise FixtureError("sample must contain both teams")
    seen_teams, seen_players = set(), set()
    fields = {name: Counter() for name, *_ in FIELDS}
    pairs = {success: Counter() for success, _ in COUNT_PAIRS}
    totals = Counter()
    team_minutes = []
    for row in rows:
        team = positive(obj(row.get("team"), "team").get("id"), "sample team")
        if team not in (match.home, match.away) or team in seen_teams:
            raise FixtureError("sample team identity mismatch")
        seen_teams.add(team)
        players = row.get("players")
        if not isinstance(players, list) or not players:
            raise FixtureError("empty player response for team")
        known_minutes = 0
        team_total = Counter()
        for p in players:
            p = obj(p, "player row")
            ident = positive(obj(p.get("player"), "player").get("id"), "player")
            if ident in seen_players:
                raise FixtureError("duplicate player within fixture")
            seen_players.add(ident)
            stats = p.get("statistics")
            if not isinstance(stats, list) or len(stats) != 1:
                raise FixtureError("expected one match-statistics record per player")
            stat = obj(stats[0], "statistics")
            values = {}
            statuses = {}
            for name, group, key in FIELDS:
                part = stat.get(group)
                if part is not None and not isinstance(part, dict):
                    raise FixtureError("invalid statistic group")
                raw = part.get(key) if part else None
                limit = 130 if name == "minutes" else None
                if raw is None:
                    statuses[name] = "missing"
                elif type(raw) is int and raw >= 0 and (limit is None or raw <= limit):
                    values[name] = raw
                    statuses[name] = "zero" if raw == 0 else "positive"
                else:
                    statuses[name] = "invalid"
            totals["listed_players"] += 1
            if statuses["minutes"] == "missing":
                totals["unknown_minutes"] += 1
                continue
            if statuses["minutes"] == "invalid":
                totals["invalid_minutes"] += 1
                continue
            if values["minutes"] == 0:
                totals["zero_minutes"] += 1
                if any(values.get(k, 0) > 0 for k in values if k != "minutes"):
                    totals["zero_minutes_nonzero_stat"] += 1
                continue
            totals["positive_minutes_players"] += 1
            known_minutes += values["minutes"]
            team_total["positive"] += 1
            for key, status in statuses.items():
                fields[key][status] += 1
            for success, attempt in COUNT_PAIRS:
                if success not in values or attempt not in values:
                    pairs[success]["missing_or_invalid"] += 1
                elif values[success] > values[attempt]:
                    pairs[success]["inconsistent"] += 1
                elif values[attempt] == 0:
                    pairs[success]["zero_exposure"] += 1
                else:
                    pairs[success]["valid_positive_exposure"] += 1
        # This is a diagnostic only; substitutions, cards, stoppage and
        # provider nominal-minute conventions can affect the team total.
        team_minutes.append({"known_positive_minutes_sum": known_minutes,
                             "positive_minutes_rows": team_total["positive"]})
    return {
        "fixture_id": match.fixture,
        "date": match.day.isoformat(),
        "barcelona_match": BARCELONA in (match.home, match.away),
        "rows": dict(totals),
        "team_minutes_diagnostics": team_minutes,
        "fields": {name: {s: count[s] for s in ("missing","invalid","zero","positive")} for name,count in fields.items()},
        "success_denominator_checks": {name: {s: count[s] for s in ("missing_or_invalid","inconsistent","zero_exposure","valid_positive_exposure")} for name,count in pairs.items()},
    }


def assemble(schedule, player_responses):
    selections, n = select_fixtures(schedule)
    if set(player_responses) != {m.fixture for m in selections}:
        raise FixtureError("sample must cover exactly the selected fixtures")
    results = [audit_match(player_responses[m.fixture], m) for m in selections]
    fields = {key: Counter() for key, *_ in FIELDS}
    pairs = {key: Counter() for key, _ in COUNT_PAIRS}
    totals = Counter()
    for result in results:
        totals.update(result["rows"])
        for key, counts in result["fields"].items():
            fields[key].update(counts)
        for key, counts in result["success_denominator_checks"].items():
            pairs[key].update(counts)
    denom = totals["positive_minutes_players"]
    # Candidate fields for later feature engineering, NOT source admission.
    candidates = []
    for key in ("passes", "shots", "dribble_attempts", "duel_attempts", "tackles", "interceptions", "blocks"):
        if denom and fields[key]["invalid"] == 0 and (fields[key]["positive"] + fields[key]["zero"]) / denom >= .9 and fields[key]["positive"] > 0:
            candidates.append(key)
    for key, attempt in (("dribble_success","dribble_attempts"),("duel_wins","duel_attempts"),("shots_on_target","shots")):
        if (attempt in candidates and pairs[key]["inconsistent"] == 0 and fields[key]["invalid"] == 0
                and (fields[key]["positive"]+fields[key]["zero"])/denom >= .9
                and pairs[key]["valid_positive_exposure"] > 0):
            candidates.append(key)
    return {
        "status": "sample_audited_not_admitted", "league_id": LEAGUE, "season": SEASON,
        "completed_fixtures_returned": n, "sample_matches": len(results),
        "totals": dict(totals),
        "field_counts_among_positive_minutes": {key: dict(c) for key,c in fields.items()},
        "success_denominator_checks": {key: dict(c) for key,c in pairs.items()},
        "candidate_fields_for_manual_review": candidates,
        "candidate_threshold": ">=90% available among known positive-minute rows, no invalid values, nonzero observed count; paired success also needs valid exposure and no count contradictions",
        "per_match": results,
        "pass_accuracy_unit_verified": False,
        "unsupported_inferences": list(FORBIDDEN_INFERENCE),
        "real_player_rankings_enabled": False,
        "next_gate": "Manually confirm units, team minutes, missingness mechanism, source permissions and independent match records before admission or feature extraction.",
    }


# Only display fixed, locally defined diagnostics, never provider error text,
# exception reprs, response bodies, filenames, request headers or API keys.
_SAFE_REASONS = frozenset((
    "invalid API key", "confirm free plan, quota and permitted use first",
    "use an interactive local terminal for hidden key entry",
    "request outside the bounded free sample scope",
    "unexpected response URL", "provider unavailable; stopped without retry",
    "provider response too large", "invalid provider JSON; no body printed",
    "invalid provider response envelope", "provider reported an error; verify free plan/season in dashboard",
    "provider response list absent", "invalid league object", "invalid league seasons list",
    "duplicate requested league-season", "invalid coverage object", "invalid fixture coverage object",
    "provider error; stopped (no raw response printed)", "unexpected endpoint response",
    "response does not match requested scope", "invalid pagination",
    "unexpected pagination; bounded audit stopped", "invalid response count", "invalid response row",
    "fixture outside target league-season", "duplicate schedule fixture",
    "non-completed fixture in FT response", "invalid fixture date", "fixture date outside 2024/25",
    "invalid team label", "inconsistent provider team label", "duplicate fixture team",
    "Barcelona provider identity unconfirmed", "not enough diverse completed fixtures",
    "sample must contain both teams", "sample team identity mismatch", "empty player response for team",
    "duplicate player within fixture", "expected one match-statistics record per player",
    "invalid statistic group", "sample must cover exactly the selected fixtures",
    "offline bundle too large", "invalid sample fixture ID",
    "two team records required", "team scope mismatch", "invalid lineup roster",
    "duplicate lineup player", "invalid lineup membership", "invalid event list",
    "substitution roster mismatch", "missing team statistics", "invalid or duplicate team statistic",
    "duplicate player", "single fixture bundle required", "fixture bundle identity mismatch",
    "embedded player statistics missing", "embedded events missing", "event team mismatch",
    "required bundled coverage not confirmed",
    *("invalid " + field + " object" for field in ("provider response", "response parameters",
       "paging", "league", "fixture", "status", "teams", "team", "player", "player row", "statistics",
       "offline bundle", "samples")),
    *("invalid " + field + " identifier" for field in ("fixture", "team", "sample team", "player")),
    *("invalid coverage flag " + field for field in ("events", "lineups", "statistics_fixtures",
       "statistics_players", "players")),
))


class ProviderReportedError(FixtureError):
    """Provider returned errors in JSON. Summarize only known key categories."""
    def __init__(self, errors):
        recognized = set()
        if isinstance(errors, dict):
            for key in errors:
                category = {
                    "token": "authentication", "key": "authentication",
                    "api_key": "authentication", "apikey": "authentication",
                    "requests": "quota", "ratelimit": "quota",
                    "plan": "plan restriction", "subscription": "plan restriction",
                    "season": "season restriction", "access": "access restriction",
                    "parameter": "request parameter", "parameters": "request parameter",
                }.get(key.lower()) if isinstance(key, str) else None
                if category:
                    recognized.add(category)
        self.categories = tuple(sorted(recognized))
        super().__init__("provider rejected request")


def safe_reason(error):
    if isinstance(error, ProviderReportedError):
        categories = ", ".join(error.categories) or "unclassified rejection"
        return "Provider reported an error (" + categories + "). Check the dashboard."
    if isinstance(error, FixtureError):
        msg = str(error)
        if msg in _SAFE_REASONS or re.fullmatch(r"provider HTTP [1-5][0-9]{2}; stopped without retry", msg):
            return msg
    if isinstance(error, KeyboardInterrupt):
        return "Audit cancelled."
    if isinstance(error, (EOFError, getpass.GetPassWarning)):
        return "Hidden key entry unavailable. Open the launcher in a normal Windows console."
    if isinstance(error, OSError):
        return "Local input/output failed."
    return "Unrecognized evidence or response shape; raw error withheld."


class AuditStopped(FixtureError):
    def __init__(self, stage, calls, cause):
        self.stage = stage
        self.calls = calls
        self.reason = safe_reason(cause)
        super().__init__(self.reason)


def check_provider_errors(document):
    if isinstance(document, dict) and document.get("errors"):
        raise ProviderReportedError(document["errors"])
    return document


class Client:
    """One explicitly bounded local session; no retry, redirects or persistence."""
    def __init__(self, secret):
        if not isinstance(secret, str) or not secret.strip() or any(ord(c)<32 or ord(c)>126 for c in secret):
            raise FixtureError("invalid API key")
        self._secret = secret.strip()
        self.calls = 0
        self.opener = build_opener(NoRedirect())

    max_requests = MAX_REQUESTS

    def allowed(self, url):
        return (
            url in (BASE+"/leagues?id=140&season=2024", BASE+"/fixtures?league=140&season=2024&status=FT")
            or re.fullmatch(re.escape(BASE)+r"/fixtures/players\?fixture=[1-9][0-9]*", url)
        )
    def get(self, url):
        if not self.allowed(url) or self.calls >= self.max_requests:
            raise FixtureError("request outside the bounded free sample scope")
        self.calls += 1
        request = Request(url, headers={"x-apisports-key": self._secret, "User-Agent": "APEX-private-audit/0.1"})
        try:
            with self.opener.open(request, timeout=25) as response:
                if response.geturl() != url:
                    raise FixtureError("unexpected response URL")
                raw = response.read(MAX_BYTES+1)
        except HTTPError as exc:
            raise FixtureError(f"provider HTTP {exc.code}; stopped without retry") from None
        except (URLError, TimeoutError, OSError):
            raise FixtureError("provider unavailable; stopped without retry") from None
        if len(raw)>MAX_BYTES:
            raise FixtureError("provider response too large")
        try:
            return decode_json(raw)
        except FixtureError:
            raise FixtureError("invalid provider JSON; no body printed") from None


def run_live(client):
    stage = "1/3 league and player-statistics coverage"
    try:
        coverage = inspect_coverage(check_provider_errors(client.get(BASE+"/leagues?id=140&season=2024")))
        if coverage.get("fixtures", {}).get("statistics_players") is not True:
            return {"status": "player_statistics_not_confirmed", "coverage": coverage, "requests": client.calls,
                    "real_player_rankings_enabled": False}
        stage = "2/3 completed 2024/25 La Liga fixture list"
        schedule = check_provider_errors(client.get(BASE+"/fixtures?league=140&season=2024&status=FT"))
        selections, _ = select_fixtures(schedule)
        # Fail fast; do not request subsequent matches after malformed evidence.
        samples = {}
        for number, match in enumerate(selections, start=1):
            stage = f"3/3 player-statistics sample {number}/3"
            body = check_provider_errors(client.get(BASE+f"/fixtures/players?fixture={match.fixture}"))
            audit_match(body, match)
            samples[match.fixture] = body
        stage = "final aggregate audit"
        return {**assemble(schedule, samples), "requests": client.calls, "coverage": coverage}
    except (FixtureError, OSError, EOFError, KeyboardInterrupt) as exc:
        raise AuditStopped(stage, client.calls, exc) from None


def run_offline(path):
    with path.open("rb") as f:
        raw = f.read(4*MAX_BYTES+1)
    if len(raw)>4*MAX_BYTES:
        raise FixtureError("offline bundle too large")
    bundle = obj(decode_json(raw), "offline bundle")
    samples = obj(bundle.get("samples"), "samples")
    ids = {}
    for key,value in samples.items():
        if not re.fullmatch(r"[1-9][0-9]*", key):
            raise FixtureError("invalid sample fixture ID")
        ids[int(key)] = value
    return assemble(bundle.get("schedule"), ids)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--request", action="store_true")
    mode.add_argument("--sample-json", type=Path, help="Authorized offline bundle (schedule and samples); no upload needed.")
    parser.add_argument("--confirm-free", action="store_true", help="Confirm $0 plan, at least five remaining requests, and authorized private research use.")
    args = parser.parse_args(argv)
    try:
        if args.request:
            if not args.confirm_free:
                raise FixtureError("confirm free plan, quota and permitted use first")
            # Never fall back to echoed key input if hidden input fails.
            import sys
            if not sys.stdin.isatty():
                raise FixtureError("use an interactive local terminal for hidden key entry")
            with warnings.catch_warnings():
                warnings.simplefilter("error", getpass.GetPassWarning)
                secret = getpass.getpass("API key (hidden, not saved): ")
            result = run_live(Client(secret))
        else:
            result = run_offline(args.sample_json)
        print(json.dumps(result, indent=2, allow_nan=False))
    except AuditStopped as exc:
        parser.exit(2, f"Sample audit stopped at: {exc.stage}\n"
                       f"Requests attempted: {exc.calls} / {MAX_REQUESTS}\n"
                       f"Reason: {exc.reason}\nNo automatic retry, key or raw response saved.\n")
    except (FixtureError, OSError, EOFError, KeyboardInterrupt, getpass.GetPassWarning) as exc:
        parser.exit(2, f"Sample audit stopped before live requests or during offline inspection.\n"
                       f"Reason: {safe_reason(exc)}\nNo automatic retry, key or raw response saved.\n")


if __name__ == "__main__":
    main()
