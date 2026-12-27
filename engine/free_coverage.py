"""Optional one-call free-plan API-Football 2024/25 coverage check.

Only probes competition metadata, not player records. No account creation,
payment, paid-season requests, saved credentials, or automatic retries.
"""
from __future__ import annotations

import argparse
from datetime import date
import getpass
import json
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

from engine.fixtures import decode_json, FixtureError, MAX_BYTES

URL = "https://v3.football.api-sports.io/leagues?id=140&season=2024"
FLAGS = ("events", "lineups", "statistics_fixtures", "statistics_players")


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        # Do not send a secret header to a redirected host.
        return None


def inspect_coverage(document):
    """Coverage flags are advertised, not a guarantee of any particular match."""
    if not isinstance(document, dict):
        raise FixtureError("invalid provider response envelope")
    if document.get("errors"):
        # Provider errors may contain request details. Never echo the raw body.
        raise FixtureError("provider reported an error; verify free plan/season in dashboard")
    response = document.get("response")
    if not isinstance(response, list):
        raise FixtureError("provider response list absent")
    found = []
    for item in response:
        if not isinstance(item, dict):
            raise FixtureError("invalid league object")
        league = item.get("league")
        if not isinstance(league, dict) or league.get("id") != 140:
            continue
        seasons = item.get("seasons")
        if not isinstance(seasons, list):
            raise FixtureError("invalid league seasons list")
        for season in seasons:
            if isinstance(season, dict) and season.get("year") == 2024:
                found.append(season)
    if not found:
        return {"status": "season_not_returned", "league_id": 140, "season": 2024,
                "player_match_aggregate_sample_validated": False}
    if len(found) != 1:
        raise FixtureError("duplicate requested league-season")
    coverage = found[0].get("coverage")
    if coverage is None:
        coverage = {}
    if not isinstance(coverage, dict):
        raise FixtureError("invalid coverage object")
    fixture = coverage.get("fixtures")
    if fixture is None:
        fixture = {}
    if not isinstance(fixture, dict):
        raise FixtureError("invalid fixture coverage object")

    def flag(obj, field):
        value = obj.get(field)
        if value is not None and type(value) is not bool:
            raise FixtureError(f"invalid coverage flag {field}")
        return value

    flags = {key: flag(fixture, key) for key in FLAGS}
    return {
        "status": "advertised_coverage_only",
        "league_id": 140, "season": 2024,
        "fixtures": flags, "season_player_statistics": flag(coverage, "players"),
        "player_match_aggregate_sample_validated": False,
        "next_gate": ("Review permitted use and retention plus 2–3 match response samples."
                      if flags["statistics_players"] is True
                      else "Do not assume player match statistics are available."),
        "not_full_event_stream": True,
    }


def request_once(secret):
    if (not isinstance(secret, str) or not secret.strip() or
            any(ord(c) < 32 or ord(c) > 126 for c in secret)):
        raise FixtureError("API key missing or invalid")
    request = Request(URL, headers={"x-apisports-key": secret.strip(),
                                    "User-Agent": "APEX-free-coverage-check/0.1"})
    try:
        with build_opener(NoRedirect()).open(request, timeout=25) as response:
            if response.geturl() != URL:
                raise FixtureError("unexpected response URL")
            raw = response.read(MAX_BYTES + 1)
    except HTTPError as exc:
        raise FixtureError(f"provider HTTP {exc.code}; stopped without retry") from None
    except (TimeoutError, URLError, OSError):
        raise FixtureError("provider request unavailable; stopped without retry") from None
    if len(raw) > MAX_BYTES:
        raise FixtureError("provider response too large")
    return inspect_coverage(decode_json(raw))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--request", action="store_true",
                       help="Make exactly one official API coverage request.")
    group.add_argument("--sample-json", type=Path, help="Inspect an authorized local response offline.")
    parser.add_argument("--confirm-free", action="store_true",
                        help="Confirm you reviewed the provider terms and are on the free plan.")
    options = parser.parse_args(argv)
    try:
        if options.request:
            if not options.confirm_free:
                raise FixtureError("confirm free plan and terms before any request")
            result = request_once(getpass.getpass("Your API key (hidden; never saved): "))
        else:
            with options.sample_json.open("rb") as f:
                raw = f.read(MAX_BYTES + 1)
            if len(raw) > MAX_BYTES:
                raise FixtureError("local response too large")
            result = inspect_coverage(decode_json(raw))
        print(json.dumps({"inspected_on_local_date": date.today().isoformat(), **result}, indent=2))
    except (FixtureError, OSError, EOFError, KeyboardInterrupt) as exc:
        # No traceback or provider payload; credentials must remain local.
        if isinstance(exc, FixtureError):
            parser.exit(2, f"Coverage check stopped: {exc}\n")
        parser.exit(2, "Coverage check stopped. No request retry or credential saved.\n")


if __name__ == "__main__":
    main()
