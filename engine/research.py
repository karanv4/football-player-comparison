"""APEX historical research engine v0.1.

A strictly scoped event-data baseline, not a validated model of innate ability.
Wyscout public 2017/18 Spanish league JSON -> auditable player/team-spell
observations -> one shared reference -> grouped style distance. No dependencies.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from datetime import date
from hashlib import sha256
import argparse
import json
import math
from pathlib import Path
from statistics import median
from typing import Any, Iterable

VERSION = "0.1.0"
SOURCE = "wyscout-public-spain-2017-18"
DOIS = {
    "events_Spain.json": "10.6084/m9.figshare.7770599.v1",
    "matches_Spain.json": "10.6084/m9.figshare.7770422.v1",
    "players.json": "10.6084/m9.figshare.7765196.v3",
    "teams.json": "10.6084/m9.figshare.7765310.v3",
}
ATTRIBUTION = (
    "Pappalardo et al. (2019), A public data set of spatio-temporal match "
    "events in soccer competitions, Scientific Data 6:236, "
    "https://doi.org/10.1038/s41597-019-0247-7; data by Wyscout, "
    "Pappalardo and Massucco, CC BY 4.0. Engine transformations by APEX."
)


class DataError(ValueError):
    """An input violates an explicit data contract; stop rather than fake data."""


def ident(value: Any, label: str, allow_zero: bool = False) -> int:
    if type(value) is not int or value < (0 if allow_zero else 1):
        raise DataError(f"invalid {label}: {value!r}")
    return value


def index(rows: Iterable[dict], key: str) -> dict[int, dict]:
    result = {}
    for row in rows:
        if not isinstance(row, dict):
            raise DataError(f"non-object row in {key} table")
        i = ident(row.get(key), key)
        if i in result:
            raise DataError(f"duplicate {key}={i}")
        result[i] = row
    return result


def sha_file(path: Path) -> str:
    digest = sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_rows(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig") as f:
        rows = json.load(f)
    if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows):
        raise DataError(f"{path.name}: expected JSON array of objects")
    return rows


@dataclass(frozen=True)
class Appearance:
    match_id: int
    player_id: int
    team_id: int
    coach_id: int | None
    nominal_minutes: int


@dataclass(frozen=True)
class Feature:
    group: str
    key: str
    label: str
    numerator: str
    denominator: str
    factor: float
    minimum: int
    unit: str
    style: bool = True


# Deliberately small proxy vocabulary. Groups have equal total weight. Names
# describe actual provider events; no event count is called close control,
# pressing, pace, creativity, potential or "true" innate DNA.
FEATURES = (
    Feature("passing", "passes_per90", "Pass-coded events / 90", "passes", "minutes", 90, 450, "per90"),
    Feature("passing", "pass_start_final_third_pct", "Pass starts in final third", "pass_final", "pass_locations", 100, 20, "percent"),
    Feature("passing", "pass_start_wide_pct", "Pass starts in outer lanes", "pass_wide", "pass_locations", 100, 20, "percent"),
    Feature("passing", "cross_share_pct", "Cross-coded share of classified passes", "crosses", "pass_subtypes", 100, 20, "percent"),
    Feature("attacking_duels", "attacking_duels_per90", "Ground attacking duels / 90", "att_duels", "minutes", 90, 450, "per90"),
    Feature("aerial_duels", "aerial_duels_per90", "Aerial duel events / 90", "aerial", "minutes", 90, 450, "per90"),
    Feature("defending_duels", "defending_duels_per90", "Ground defending duels / 90", "def_duels", "minutes", 90, 450, "per90"),
    Feature("shooting", "shots_per90", "Shot-coded events / 90", "shots", "minutes", 90, 450, "per90"),
    # Extra evidence not used in default distance.
    Feature("attacking_duels", "attacking_duel_wide_pct", "Attacking duel starts in outer lanes", "att_wide", "att_locations", 100, 10, "percent", False),
    Feature("shooting", "shot_start_final_third_pct", "Shot starts in final third", "shot_final", "shot_locations", 100, 10, "percent", False),
    Feature("execution", "pass_accuracy_pct", "Pass accuracy (tagged passes only)", "pass_accurate", "pass_outcomes", 100, 20, "percent", False),
)


def formation_appearances(match: dict, player_rows: dict, team_rows: dict) -> tuple[list[Appearance], set[tuple[int, int]]]:
    """90-minute regulation-time approximation, substitutions by recorded minute.

    Dismissed players are excluded for that match (minute not reliably available
    in the lineup table). Unsupported or inconsistent formations quarantine the
    *entire* match. Unknown bench players do not contribute minutes.
    """
    match_id = ident(match.get("wyId"), "match ID")
    if match.get("status") != "Played" or match.get("duration") != "Regular":
        raise DataError("not a completed regulation match")
    td = match.get("teamsData")
    if not isinstance(td, dict) or len(td) != 2:
        raise DataError("expected two teams")
    appearances: list[Appearance] = []
    excluded: set[tuple[int, int]] = set()
    matched_players: set[int] = set()
    for team_key, team in td.items():
        team_id = ident(team.get("teamId"), "team ID")
        if str(team_id) != team_key or team_id not in team_rows:
            raise DataError("invalid team join")
        if team.get("hasFormation") != 1 or not isinstance(team.get("formation"), dict):
            raise DataError("formation unavailable")
        f = team["formation"]
        lineup, bench, subs = f.get("lineup"), f.get("bench"), f.get("substitutions")
        if not isinstance(lineup, list) or len(lineup) != 11 or not isinstance(bench, list):
            raise DataError("formation not eleven starters plus bench")
        if "substitutions" not in f:
            raise DataError("substitution record missing")
        if subs is None or subs == "null":
            subs = []
        if not isinstance(subs, list):
            raise DataError("invalid substitutions")
        all_players = index([*lineup, *bench], "playerId")
        if any(i not in player_rows or i in matched_players for i in all_players):
            raise DataError("invalid player join or player listed by two teams")
        matched_players.update(all_players)
        current = {row["playerId"]: 0 for row in lineup}
        eligible_bench = {row["playerId"] for row in bench}
        ended = {}
        # Sorting does not resolve contradictory substitutions at one minute.
        def sub_min(s):
            minute = s.get("minute")
            if type(minute) is not int or not 0 <= minute <= 120:
                raise DataError("invalid substitution minute")
            return min(90, minute)
        for sub in sorted(subs, key=sub_min):
            minute = sub_min(sub)
            off = ident(sub.get("playerOut"), "substitution out")
            on = ident(sub.get("playerIn"), "substitution in")
            if off not in current or on not in eligible_bench or on in current or on in ended:
                raise DataError("inconsistent substitution")
            start = current.pop(off)
            if minute < start:
                raise DataError("substitution out before on")
            ended[off] = minute - start
            current[on] = minute
            eligible_bench.remove(on)
        ended.update({i: 90 - start for i, start in current.items()})
        coach = team.get("coachId")
        coach = coach if type(coach) is int and coach > 0 else None
        for i, minutes in ended.items():
            row = all_players[i]
            # The public lineup table may encode a dismissal as a nonzero
            # redCards field. A separately tagged dismissal is handled below.
            red = row.get("redCards", row.get("redCard", 0))
            if red not in (0, None, False, "", "0"):
                excluded.add((team_id, i))
            elif minutes <= 0:
                excluded.add((team_id, i))
            else:
                appearances.append(Appearance(match_id, i, team_id, coach, minutes))
    return appearances, excluded


def coord(event: dict) -> tuple[float, float] | None:
    positions = event.get("positions")
    if not isinstance(positions, list) or not positions or not isinstance(positions[0], dict):
        return None
    x, y = positions[0].get("x"), positions[0].get("y")
    if any(type(v) not in (int, float) or not math.isfinite(v) or not 0 <= v <= 100 for v in (x, y)):
        return None
    return x / 100, y / 100  # Provider orientation: attack towards x=1.


def event_tags(event: dict) -> set[int]:
    tags = event.get("tags")
    if not isinstance(tags, list):
        return set()
    return {t["id"] for t in tags if isinstance(t, dict) and type(t.get("id")) is int}


def tally(counts: Counter, event: dict) -> None:
    e, sub = event.get("eventId"), event.get("subEventId")
    start = coord(event)
    tags = event_tags(event)
    if e == 8:  # Pass-coded event; direct restarts have other event types.
        counts["passes"] += 1
        if type(sub) is int and 80 <= sub <= 86:
            counts["pass_subtypes"] += 1
            counts["crosses"] += sub == 80
        if start is not None:
            x, y = start
            counts["pass_locations"] += 1
            counts["pass_final"] += x >= 2 / 3
            counts["pass_wide"] += y < .25 or y > .75
        if (1801 in tags) != (1802 in tags):
            counts["pass_outcomes"] += 1
            counts["pass_accurate"] += 1801 in tags
    elif e == 1 and sub == 11:
        counts["att_duels"] += 1
        if start is not None:
            counts["att_locations"] += 1
            counts["att_wide"] += start[1] < .25 or start[1] > .75
    elif e == 1 and sub == 10:
        counts["aerial"] += 1
    elif e == 1 and sub == 12:
        counts["def_duels"] += 1
    elif e == 10:
        counts["shots"] += 1
        if start is not None:
            counts["shot_locations"] += 1
            counts["shot_final"] += start[0] >= 2 / 3


def extract_value(spec: Feature, counts: Counter) -> dict:
    n, d = counts[spec.numerator], counts[spec.denominator]
    # Missing spatial/outcome tags mean no valid sample, not zero behaviour.
    status = "observed" if d >= spec.minimum else "no_exposure" if d == 0 else "low_support"
    # Don't infer a geographic tendency from a badly incomplete coordinate set.
    parent = {"pass_locations": "passes", "att_locations": "att_duels", "shot_locations": "shots",
              "pass_outcomes": "passes", "pass_subtypes": "passes"}.get(spec.denominator)
    if parent and counts[parent] and d / counts[parent] < .90:
        status = "incomplete_evidence"
    return {"value": n / d * spec.factor if status == "observed" else None,
            "numerator": n, "denominator": d, "status": status}


def build_profiles(matches: list[dict], events: list[dict], players: list[dict], teams: list[dict], *,
                   synthetic: bool = False, manifest: dict | None = None) -> dict:
    """Create profiles by player + team spell (season aggregate per club).

    Hard-fail on duplicate identities and incompatible corpus. Quarantine a
    malformed formation or incomplete event match, not just its denominator.
    """
    if not synthetic and manifest is None:
        raise DataError("real data requires a source manifest")
    mi, pi, ti = index(matches, "wyId"), index(players, "wyId"), index(teams, "wyId")
    if not mi or not events or not pi or not ti:
        raise DataError("empty required source table")
    if not synthetic:
        if len(mi) != 380 or len(events) != 628659:
            raise DataError(f"expected published Spain release counts (380 matches, 628659 events); got {len(mi)}, {len(events)}")
        # Count/date checks are a sanity gate, not proof of publisher identity.
        try:
            dates = [date.fromisoformat(m["dateutc"][:10]) for m in matches]
        except (KeyError, TypeError, ValueError) as exc:
            raise DataError("missing or invalid match date") from exc
        if any(not date(2017, 7, 1) <= d <= date(2018, 6, 30) for d in dates):
            raise DataError("match date outside historical 2017/18 season")
    seasons = {(m.get("competitionId"), m.get("seasonId")) for m in matches}
    if len(seasons) != 1 or any(type(v) is not int or v <= 0 for pair in seasons for v in pair):
        raise DataError("one known competition and season required")
    by_match: dict[int, list[dict]] = defaultdict(list)
    seen = set()
    for event in events:
        event_id = ident(event.get("id"), "event ID")
        m = ident(event.get("matchId"), "event match ID")
        if event_id in seen or m not in mi:
            raise DataError(f"duplicate event ID or unmatched event match: {event_id}")
        seen.add(event_id)
        by_match[m].append(event)

    quality = Counter()
    quarantine = []
    observations: dict[tuple[int, int], Counter] = defaultdict(Counter)
    profile_matches: dict[tuple[int, int], set[int]] = defaultdict(set)
    profile_coaches: dict[tuple[int, int], set[int]] = defaultdict(set)
    for match_id, match in sorted(mi.items()):
        evs = by_match[match_id]
        try:
            apps, excluded = formation_appearances(match, pi, ti)
            teams_expected = {a.team_id for a in apps}
            if len(teams_expected) != 2 or {(e.get("teamId"), e.get("matchPeriod")) for e in evs
                                           if e.get("matchPeriod") in ("1H", "2H")} != {
                                               (team, period) for team in teams_expected for period in ("1H", "2H")
                                           }:
                raise DataError("incomplete event coverage for two teams/two halves")
            # Reject invalid event keys/periods at match level. An event from
            # an unnamed actor (0) is allowed, but not assigned to a player.
            for e in evs:
                if e.get("matchPeriod") not in ("1H", "2H"):
                    raise DataError("unexpected event period")
                ident(e.get("playerId"), "event player ID", allow_zero=True)
                ident(e.get("teamId"), "event team ID")
                if ident(e.get("eventId"), "event type") not in range(1, 11):
                    raise DataError("unknown event type")
                sec = e.get("eventSec")
                if type(sec) not in (int, float) or not math.isfinite(sec) or sec < 0:
                    raise DataError("invalid event clock")
            # Wyscout foul tags 1701 red, 1703 second yellow. Exclude a
            # dismissed player's entire appearance, never assume 90 min.
            for e in evs:
                if e.get("eventId") == 2 and event_tags(e) & {1701, 1703} and e["playerId"]:
                    excluded.add((e["teamId"], e["playerId"]))
            app_keys = {(a.team_id, a.player_id) for a in apps}
            # A nonzero event actor must have joined a playing appearance
            # or be a deliberately excluded player. Otherwise exposure is
            # unreliable and we quarantine this match.
            if any(e["playerId"] and (e["teamId"], e["playerId"]) not in app_keys | excluded for e in evs):
                raise DataError("event actor absent from playing formation")
        except (DataError, KeyError, TypeError, AttributeError) as exc:
            quarantine.append({"match_id": match_id, "reason": str(exc), "event_rows": len(evs)})
            quality["quarantined_matches"] += 1
            quality["quarantined_event_rows"] += len(evs)
            continue
        accepted = {(a.team_id, a.player_id): a for a in apps if (a.team_id, a.player_id) not in excluded}
        quality["accepted_matches"] += 1
        quality["excluded_appearances"] += len(excluded)
        quality["accepted_appearances"] += len(accepted)
        for a in accepted.values():
            key = a.player_id, a.team_id
            observations[key]["minutes"] += a.nominal_minutes
            quality["accepted_nominal_minutes"] += a.nominal_minutes
            profile_matches[key].add(match_id)
            if a.coach_id:
                profile_coaches[key].add(a.coach_id)
        for e in evs:
            key = (e["playerId"], e["teamId"])
            if (e["teamId"], e["playerId"]) in accepted:
                tally(observations[key], e)
                quality["assigned_event_rows"] += 1
            else:
                quality["unassigned_event_rows"] += 1
    if not observations:
        raise DataError("no usable match appearances")

    profiles = []
    for (pid, tid), counts in sorted(observations.items()):
        p, t = pi[pid], ti[tid]
        role = p.get("role") or {}
        code = role.get("code3") if isinstance(role, dict) else None
        code2 = role.get("code2") if isinstance(role, dict) else None
        family = "goalkeeper" if code == "GKP" or code2 == "GK" else (
            "outfield" if code in ("DEF", "MID", "FWD") or code2 in ("DF", "MD", "MF", "FW") else "unknown")
        profiles.append({
            "profile_id": f"{'fixture' if synthetic else 'wyscout'}:{pid}:team:{tid}:season:{next(iter(seasons))[1]}", "player_id": pid, "team_id": tid,
            "name": p.get("shortName") or p.get("shortName2") or f"Player {pid}",
            "team": t.get("name") or f"Team {tid}", "nominal_role": code or code2,
            "family": family, "minutes_nominal": counts["minutes"],
            "match_ids": sorted(profile_matches[(pid, tid)]),
            "coach_ids": sorted(profile_coaches[(pid, tid)]),
            "observations": dict(sorted(counts.items())),
            "features": {f.key: extract_value(f, counts) for f in FEATURES},
        })
    # In a real run hashes identify the exact bytes; a named release is
    # not equivalent to a publisher checksum verification.
    result = {"schema_version": VERSION, "source": "fictional-fixture" if synthetic else SOURCE,
              "synthetic": synthetic, "validation": "fixture-only" if synthetic else "real-data-not-spot-audited",
              "manifest": manifest, "attribution": None if synthetic else ATTRIBUTION,
              "competition_season_ids": list(next(iter(seasons))), "quality": {
                  **dict(quality), "source_match_rows": len(matches), "source_event_rows": len(events),
                  "quarantine": quarantine,
              },
              "feature_dictionary": [asdict(f) for f in FEATURES], "profiles": profiles}
    # This fit is diagnostic on the supplied cohort. It has not been
    # independently evaluated; the CLI locks real-player rankings.
    result["reference"] = fit_reference(profiles)
    return result


def quantile(values: list[float], q: float) -> float:
    values = sorted(values)
    if not values:
        raise DataError("empty reference distribution")
    k = (len(values) - 1) * q
    lo, hi = math.floor(k), math.ceil(k)
    return values[lo] * (hi - k) + values[hi] * (k - lo) if hi != lo else values[lo]


def eligible(p: dict) -> bool:
    return p["family"] == "outfield" and all(
        p["features"][f.key]["status"] == "observed" for f in FEATURES if f.style
    )


def fit_reference(profiles: list[dict]) -> dict:
    """One reference for every candidate. No query-dependent scaling.

    Strict full common coverage is intentionally conservative; nulls do not
    become zero. Median/IQR scaling; constant features excluded. A small
    fixture cohort is permitted for test/demo, not scientific validation.
    """
    cohort = [p for p in profiles if eligible(p)]
    stats = {}
    omitted = []
    for f in FEATURES:
        if not f.style:
            continue
        vals = [float(p["features"][f.key]["value"]) for p in cohort]
        if len(vals) < 2:
            omitted.append({"key": f.key, "reason": "insufficient_reference"})
            continue
        spread = quantile(vals, .75) - quantile(vals, .25)
        if spread <= 1e-12:
            omitted.append({"key": f.key, "reason": "zero_IQR"})
            continue
        stats[f.key] = {"median": median(vals), "iqr": spread, "group": f.group}
    groups = Counter(s["group"] for s in stats.values())
    for s in stats.values():
        s["weight"] = 1 / len(groups) / groups[s["group"]]
    ids = sorted(p["profile_id"] for p in cohort)
    # The ID fingerprints both the reference population and parameters.
    payload = {"cohort": ids, "stats": stats, "omitted": omitted, "version": VERSION}
    rid = sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()[:16]
    return {"id": rid, "cohort_ids": ids, "features": stats, "omitted": omitted,
            "eligible_count": len(ids), "groups": sorted(groups),
            "status": "provisional" if len(ids) >= 2 and len(groups) == 5 else "insufficient_reference",
            "method": "median/IQR; equal groups; complete common style features"}


def compare(a: dict, b: dict, reference: dict) -> dict:
    if (reference["status"] != "provisional" or not eligible(a) or not eligible(b)
            or a["profile_id"] not in reference["cohort_ids"] or b["profile_id"] not in reference["cohort_ids"]):
        return {"status": "unavailable", "reason": "insufficient compatible common style evidence"}
    parts = []
    for key, s in reference["features"].items():
        av, bv = a["features"][key]["value"], b["features"][key]["value"]
        gap = abs(av - bv) / s["iqr"]
        parts.append({"key": key, "group": s["group"], "a": av, "b": bv, "gap_iqr": gap,
                      "weight": s["weight"], "contribution": gap * s["weight"]})
    parts.sort(key=lambda p: (-p["contribution"], p["key"]))
    return {"status": "observed_style_distance", "distance": math.fsum(p["contribution"] for p in parts),
            "reference_id": reference["id"], "shared_dimensions": len(parts),
            "contributions": parts, "excluded_reference_features": reference["omitted"]}


def rank(query: dict, profiles: list[dict], reference: dict, limit: int = 10) -> list[dict]:
    if type(limit) is not int or not 1 <= limit <= 100:
        raise ValueError("limit must be 1..100")
    matches = []
    for candidate in profiles:
        if candidate["player_id"] == query["player_id"]:
            continue  # Exclude self and other spells of same person.
        comparison = compare(query, candidate, reference)
        if comparison["status"] == "observed_style_distance":
            matches.append({"profile_id": candidate["profile_id"], "name": candidate["name"],
                            "team": candidate["team"], "minutes_nominal": candidate["minutes_nominal"], **comparison})
    matches.sort(key=lambda m: (round(m["distance"], 12), m["profile_id"]))
    return matches[:limit]


def load_wyscout(data: Path) -> dict:
    files = {name: data / name for name in DOIS}
    if missing := [name for name, path in files.items() if not path.is_file()]:
        raise DataError("missing source files: " + ", ".join(missing))
    manifest = {"source": SOURCE, "release_checksum_verified": False,
                "rights": "CC BY 4.0 per NLM Dataset Catalog; verify downloaded versions",
                "files": {name: {"doi": DOIS[name], "sha256": sha_file(path), "bytes": path.stat().st_size}
                          for name, path in files.items()}}
    rows = {name: read_rows(path) for name, path in files.items()}
    if any(sha_file(path) != manifest["files"][name]["sha256"] for name, path in files.items()):
        raise DataError("source bytes changed during read; use immutable local copies")
    return build_profiles(rows["matches_Spain.json"], rows["events_Spain.json"],
                          rows["players.json"], rows["teams.json"], manifest=manifest)


def write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        raise DataError(f"refusing to overwrite existing artifact: {path}")
    with path.open("x", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False, allow_nan=False)
        f.write("\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    build = sub.add_parser("build", help="build historical profiles from four local JSON source files")
    build.add_argument("--data", type=Path, required=True)
    build.add_argument("--out", type=Path, required=True)
    demo = sub.add_parser("demo", help="run end-to-end on explicitly fictional source data")
    demo.add_argument("--out", type=Path, required=True)
    search = sub.add_parser("search", help="rank using a generated research artifact")
    search.add_argument("--artifact", type=Path, required=True)
    search.add_argument("--profile", required=True, help="exact profile ID from artifact")
    search.add_argument("--limit", default=10, type=int)
    try:
        args = parser.parse_args()
        if args.command == "search":
            artifact = json.loads(args.artifact.read_text(encoding="utf-8"))
            if artifact.get("schema_version") != VERSION:
                raise DataError("incompatible artifact schema")
            if not artifact.get("synthetic"):
                raise DataError("real-player rankings locked until source audit and spot checks; inspect profiles first")
            query = next((p for p in artifact["profiles"] if p["profile_id"] == args.profile), None)
            if query is None:
                raise DataError("profile ID not found")
            out = {"source": artifact["source"], "query": query["profile_id"],
                   "ranking": rank(query, artifact["profiles"], artifact["reference"], args.limit)}
            print(json.dumps(out, indent=2, ensure_ascii=False, allow_nan=False))
        else:
            if args.command == "demo":
                from .research_demo import fictional_source
                artifact = build_profiles(*fictional_source(), synthetic=True)
            else:
                artifact = load_wyscout(args.data)
            write_json(args.out, artifact)
            print(json.dumps({"artifact": str(args.out), "source": artifact["source"],
                              "profiles": len(artifact["profiles"]),
                              "eligible_reference": artifact["reference"]["eligible_count"],
                              "reference_status": artifact["reference"]["status"],
                              "quality": artifact["quality"]}, indent=2))
    except (DataError, OSError, json.JSONDecodeError, ValueError) as exc:
        parser.exit(2, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
