"""Recent La Liga fixture context: versioned, no-cost, no player inference.

Only reads the admitted OpenFootball Spain men's first-division snapshot.
Does not turn game results into player DNA, standings or tactical scores.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import date
import hashlib
import json
from pathlib import Path
import re
import tempfile
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

VERSION = "0.1.0"
REPO = "openfootball/football.json"
SOURCE = "openfootball-football-json"
SEASONS = ("2024-25", "2025-26", "2026-27")
ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MANIFEST = ROOT / "docs/source_manifests/openfootball_laliga.json"
DEFAULT_DATA = ROOT / "data/apex-private"
FOCAL_TEAM = "FC Barcelona"
MAX_BYTES = 1_000_000
ARTIFACTS = ("LICENSE.md", *(f"{s}/es.1.json" for s in SEASONS))


class FixtureError(ValueError):
    """Unadmitted, corrupted or inconsistent input; stop without guessing."""


def require_date(value, label):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise FixtureError(f"{label}: expected YYYY-MM-DD")
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise FixtureError(f"{label}: invalid calendar date {value}") from exc


def decode_json(raw):
    def no_duplicate_keys(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise FixtureError(f"duplicate JSON key {key!r}")
            result[key] = value
        return result

    def reject_nonfinite(value):
        raise FixtureError(f"nonfinite JSON number: {value}")

    try:
        return json.loads(raw.decode("utf-8"), object_pairs_hook=no_duplicate_keys,
                          parse_constant=reject_nonfinite)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise FixtureError("invalid UTF-8 JSON") from exc


def git_blob_sha(raw):
    """Git hash includes a blob header; SHA-256 below protects the raw bytes."""
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


def manifest_read(path):
    m = decode_json(Path(path).read_bytes())
    if (not isinstance(m, dict) or type(m.get("schema_version")) is not int
            or m["schema_version"] != 1
            or m.get("source_id") != SOURCE or m.get("repository") != REPO
            or m.get("admission") != "fixture-context-only"
            or m.get("license") != "CC0-1.0"
            or not isinstance(m.get("commit"), str)
            or not re.fullmatch(r"[0-9a-f]{40}", m["commit"])):
        raise FixtureError("unrecognized or unadmitted source manifest")
    require_date(m.get("reviewed_on"), "manifest review date")
    entries = m.get("artifacts")
    if not isinstance(entries, dict) or set(entries) != set(ARTIFACTS):
        raise FixtureError("manifest must pin the license and exactly three Spain seasons")
    for path, entry in entries.items():
        if (not isinstance(entry, dict)
                or type(entry.get("bytes")) is not int or not 0 < entry["bytes"] <= MAX_BYTES
                or not isinstance(entry.get("git_blob_sha1"), str)
                or not re.fullmatch(r"[0-9a-f]{40}", entry["git_blob_sha1"])
                or not isinstance(entry.get("sha256"), str)
                or not re.fullmatch(r"[0-9a-f]{64}", entry["sha256"])):
            raise FixtureError(f"invalid manifest entry: {path}")
    return m


def source_url(manifest, artifact):
    if artifact not in ARTIFACTS:
        raise FixtureError("unknown artifact")
    return f"https://raw.githubusercontent.com/{REPO}/{manifest['commit']}/{artifact}"


def check_bytes(raw, artifact, manifest):
    entry = manifest["artifacts"][artifact]
    if (len(raw) != entry["bytes"]
            or hashlib.sha256(raw).hexdigest() != entry["sha256"]
            or git_blob_sha(raw) != entry["git_blob_sha1"]):
        raise FixtureError(f"{artifact}: bytes do not match pinned manifest; stop, do not overwrite")
    return raw


def atomic_write(path, raw):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    # Unique temporary file avoids collisions when interrupted.
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".apex-", delete=False) as f:
        temp = Path(f.name)
        try:
            f.write(raw)
        except BaseException:
            f.close()
            temp.unlink(missing_ok=True)
            raise
    try:
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def read_checked(path, artifact, manifest):
    if not path.is_file():
        raise FixtureError(f"missing {path}; run the fetch command from your local machine")
    with path.open("rb") as f:
        raw = f.read(MAX_BYTES + 1)
    return check_bytes(raw, artifact, manifest)


def fetch(manifest, raw_root):
    """One bounded official request per absent artifact; no API key, no retries on 403.

    Existing files are verified, never overwritten on mismatch. Downloads are
    retained only after both hashes agree; no unpinned live URL or paid endpoint.
    """
    for artifact in ARTIFACTS:
        out = Path(raw_root) / artifact
        if out.exists():
            read_checked(out, artifact, manifest)
            continue
        url = source_url(manifest, artifact)
        try:
            request = Request(url, headers={"User-Agent": "APEX-fixture-research/0.1"})
            with urlopen(request, timeout=30) as response:
                if response.geturl() != url:
                    raise FixtureError(f"{artifact}: unexpected redirect")
                raw = response.read(MAX_BYTES + 1)
        except HTTPError as exc:
            raise FixtureError(f"{artifact}: HTTP {exc.code}; no bypass/retry") from exc
        except (URLError, TimeoutError) as exc:
            raise FixtureError(f"{artifact}: official download failed: {exc}") from exc
        raw = check_bytes(raw, artifact, manifest)
        if out.exists():  # another completed run must still match
            read_checked(out, artifact, manifest)
        else:
            atomic_write(out, raw)


def team_label(value, label):
    if (not isinstance(value, str) or not value or value != value.strip()
            or len(value) > 120 or any(ord(c) < 32 for c in value)):
        raise FixtureError(f"{label}: invalid provider team label")
    return value


def pair(value, label):
    if (not isinstance(value, list) or len(value) != 2
            or any(type(x) is not int or x < 0 for x in value)):
        raise FixtureError(f"{label}: invalid two-team score")
    return value


def parse_score(row, label):
    """The exact files include both {ft:[...], ht:[...]} and [0,0].

    A flat pair is a full-time score in these releases (observed score-only
    draws; no half-time data inferred). Missing/null score remains unknown.
    """
    if "score" not in row or row["score"] is None:
        return None, None, "absent"
    s = row["score"]
    if isinstance(s, list):
        return pair(s, label), None, "flat"
    if not isinstance(s, dict) or not set(s).issubset({"ft", "ht"}) or "ft" not in s:
        raise FixtureError(f"{label}: unknown score layout")
    ft = pair(s["ft"], f"{label} FT")
    ht = pair(s["ht"], f"{label} HT") if "ht" in s else None
    if ht is not None and any(a > b for a, b in zip(ht, ft)):
        raise FixtureError(f"{label}: half-time goals exceed full-time goals")
    return ft, ht, "object"


def fixture_identity(season, home, away):
    # Reordering or rescheduling cannot change this ID; a provider label
    # correction can. No cross-provider/team-name identity resolution implied.
    payload = json.dumps([SOURCE, "es.1", season, home, away], ensure_ascii=False,
                         separators=(",", ":")).encode("utf-8")
    return "of-" + hashlib.sha256(payload).hexdigest()[:24]


def parse_season(document, season, cutoff):
    if season not in SEASONS or type(cutoff) is not date:
        raise FixtureError("unsupported season or cutoff")
    start_year = int(season[:4])
    expected_name = f"Spain Primera División {start_year}/{season[-2:]}"
    if not isinstance(document, dict) or document.get("name") != expected_name:
        raise FixtureError(f"{season}: provider competition/season mismatch")
    matches = document.get("matches")
    if not isinstance(matches, list) or len(matches) != 380:
        raise FixtureError(f"{season}: expected 380 schedule rows")
    rows, seen, team_rounds = [], set(), set()
    round_counts = Counter()
    raw_shapes = Counter()
    masked = 0
    for n, row in enumerate(matches, 1):
        label = f"{season} row {n}"
        if not isinstance(row, dict):
            raise FixtureError(f"{label}: non-object row")
        home = team_label(row.get("team1"), label)
        away = team_label(row.get("team2"), label)
        if home.casefold() == away.casefold() or (home, away) in seen:
            raise FixtureError(f"{label}: self-match or duplicate ordered pairing")
        seen.add((home, away))
        r = row.get("round")
        if not isinstance(r, str) or not re.fullmatch(r"Matchday (?:[1-9]|[12][0-9]|3[0-8])", r):
            raise FixtureError(f"{label}: invalid matchday {r!r}")
        round_no = int(r.split()[-1])
        round_counts[round_no] += 1
        for team in (home, away):
            if (round_no, team) in team_rounds:
                raise FixtureError(f"{label}: team repeated within matchday")
            team_rounds.add((round_no, team))
        when = require_date(row.get("date"), label)
        if not date(start_year, 7, 1) <= when < date(start_year + 1, 7, 1):
            raise FixtureError(f"{label}: date outside season window")
        clock = row.get("time")
        if clock is not None and (not isinstance(clock, str)
                or not re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]", clock)):
            raise FixtureError(f"{label}: invalid local clock")
        ft, ht, shape = parse_score(row, label)
        raw_shapes[shape] += 1
        if when > cutoff:
            if ft is not None:
                masked += 1
            ft = ht = None
            status = "scheduled_after_cutoff"
        elif ft is None:
            status = "no_result_recorded"
        else:
            status = "result_recorded"
        rows.append({
            "fixture_id": fixture_identity(season, home, away), "season": season,
            "competition": "es.1", "matchday": round_no,
            "source_date": when.isoformat(), "source_local_time": clock,
            "home_team_label": home, "away_team_label": away,
            "status": status, "full_time_score": ft, "half_time_score": ht,
            "source_row": n, "source_artifact": f"{season}/es.1.json",
        })
    teams = sorted({t for ab in seen for t in ab})
    if (len(teams) != 20 or len({t.casefold() for t in teams}) != 20
            or set(seen) != {(a, b) for a in teams for b in teams if a != b}
            or round_counts != Counter({i: 10 for i in range(1, 39)})):
        raise FixtureError(f"{season}: inconsistent complete double round-robin schedule")
    if len({x["fixture_id"] for x in rows}) != len(rows):
        raise FixtureError("fixture ID collision")
    rows.sort(key=lambda x: (x["source_date"], x["source_local_time"] or "",
                            x["home_team_label"], x["away_team_label"]))
    return rows, {"source_score_layouts": dict(sorted(raw_shapes.items())),
                  "source_results_masked_after_cutoff": masked}


def summarize(rows, cutoff, focus=None):
    if focus is not None:
        rows = [r for r in rows if focus in (r["home_team_label"], r["away_team_label"])]
        if not rows:
            raise FixtureError("focus team missing; never auto-map similar names")
    recorded = [r for r in rows if r["status"] == "result_recorded"]
    unresolved = [r for r in rows if r["status"] == "no_result_recorded"]
    upcoming = [r for r in rows if r["status"] == "scheduled_after_cutoff"]
    due = len(recorded) + len(unresolved)
    latest = max((r["source_date"] for r in recorded), default=None)
    return {
        "schedule_rows": len(rows), "scheduled_on_or_before_cutoff": due,
        "results_recorded_by_cutoff": len(recorded),
        "on_or_before_cutoff_without_result": len(unresolved),
        "scheduled_after_cutoff": len(upcoming),
        "result_coverage_of_due_schedule_pct": round(100 * len(recorded) / due, 2) if due else None,
        "latest_recorded_result_date": latest,
        "days_since_latest_result_at_cutoff": (cutoff - date.fromisoformat(latest)).days if latest else None,
        "result_coverage_status": ("no_due_fixtures" if due == 0 else
                                   "incomplete" if unresolved else "all_due_schedule_has_results"),
    }


def build(manifest, raw_root, as_of):
    # Read all four verified before parsing, so corrupt sibling files cannot
    # yield a partially trusted export.
    cutoff = require_date(as_of, "analysis cutoff")
    checked = {p: read_checked(Path(raw_root) / p, p, manifest) for p in ARTIFACTS}
    all_rows, season_report = [], {}
    for season in SEASONS:
        rows, diagnostics = parse_season(decode_json(checked[f"{season}/es.1.json"]),
                                         season, cutoff)
        league = summarize(rows, cutoff)
        barca = summarize(rows, cutoff, FOCAL_TEAM)
        season_report[season] = {
            "league": league, "barcelona": barca,
            "team_count": len({r["home_team_label"] for r in rows}),
            "diagnostics": diagnostics,
        }
        all_rows.extend(rows)
    provenance = {
        "schema_version": 1, "engine_version": VERSION, "source": SOURCE,
        "source_commit": manifest["commit"], "source_reviewed_on": manifest["reviewed_on"],
        "source_license": manifest["license"],
        "source_artifacts": manifest["artifacts"], "analysis_cutoff": as_of,
        "cutoff_semantics": "inclusive source calendar date; not point-in-time knowledge reconstruction",
        "capability_tier": "fixtures-results-only", "player_dna_available": False,
        "limitations": [
            "A scheduled date without a recorded score is unresolved, not necessarily a played match.",
            "Local clock is source text; no UTC conversion or live status inference.",
            "A complete schedule does not establish up-to-date results or player events.",
            "Source match dates filter outcomes but do not establish when revisions became known.",
            "IDs are provider-label scoped; cross-source/team identity mapping is not established.",
        ],
    }
    return ({**provenance, "fixtures": all_rows},
            {**provenance, "seasons": season_report, "focus_team": FOCAL_TEAM,
             "total_schedule_rows": len(all_rows),
             "total_results_recorded": sum(v["league"]["results_recorded_by_cutoff"]
                                           for v in season_report.values())})


def write_immutable(path, raw):
    """Reuse byte-identical output; conflicting content requires a new version."""
    if path.exists():
        if path.read_bytes() != raw:
            raise FixtureError(f"{path}: conflicting output for this source/version/cutoff")
        return
    atomic_write(path, raw)


def json_bytes(value):
    return (json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + "\n").encode("utf-8")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("fetch", "build"))
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA,
                        help="Private data directory, outside committed source")
    parser.add_argument("--as-of", help="Inclusive date; defaults to pinned review date")
    options = parser.parse_args(argv)
    try:
        manifest = manifest_read(options.manifest)
        raw_root = options.data_dir / "openfootball"
        if options.command == "fetch":
            fetch(manifest, raw_root)
            print(f"Four pinned artifacts verified in {raw_root}")
        else:
            index, report = build(manifest, raw_root, options.as_of or manifest["reviewed_on"])
            output = (options.data_dir / "canonical" / manifest["commit"] /
                      f"fixtures-v{VERSION}" / report["analysis_cutoff"])
            write_immutable(output / "fixture_index.json", json_bytes(index))
            write_immutable(output / "fixture_report.json", json_bytes(report))
            for season, result in report["seasons"].items():
                league, barca = result["league"], result["barcelona"]
                print(f"{season}: {league['results_recorded_by_cutoff']}/{league['schedule_rows']} "
                      f"results; {league['on_or_before_cutoff_without_result']} unresolved due rows; "
                      f"Barca {barca['results_recorded_by_cutoff']}/{barca['schedule_rows']}; "
                      f"latest {league['latest_recorded_result_date']}")
            print(f"Fixture-only outputs (no player DNA): {output}")
    except (FixtureError, OSError) as exc:
        parser.exit(2, f"Input error: {exc}\n")


if __name__ == "__main__":
    main()
