"""Invented raw-format event rows to exercise the *same* adapter and math.

No real players, matches, scouting scores or observations. The deliberately
similar examples share pass/duel/shot tendencies but differ in pass accuracy.
"""
from __future__ import annotations


def fictional_source() -> tuple[list[dict], list[dict], list[dict], list[dict]]:
    teams = [{"wyId": 100, "name": "Fictional Emerald FC"},
             {"wyId": 200, "name": "Fictional Rose FC"}]
    players = []
    for i in range(1, 23):
        k = (i - 1) % 11
        label = ("Demo Wide A" if i == 2 else "Demo Wide B" if i == 13 else f"Demo Player {i:02}")
        players.append({"wyId": i, "shortName": label,
                        "role": {"code3": "GKP" if k == 0 else ["DEF", "MID", "FWD"][k % 3]}})
    matches, events = [], []
    event_id = 0
    # Six invented matches, enough nominal exposure to exercise min support.
    for week in range(1, 7):
        match_id = 1000 + week
        team_data = {}
        for team_id, start in [(100, 1), (200, 12)]:
            ids = list(range(start, start + 11))
            team_data[str(team_id)] = {"teamId": team_id, "coachId": team_id + 1000, "hasFormation": 1,
                                        "formation": {"lineup": [{"playerId": i, "redCards": 0} for i in ids],
                                                      "bench": [], "substitutions": []}}
            for player_id in ids:
                k = (player_id - start)
                # Matched role-like behaviours across sides, including A/B.
                # Each action family varies across k so the reference is non-constant.
                patterns = [(8, 85, 16 + 4 * k), (1, 11, 2 + k),
                            (1, 10, 1 + (k * 3) % 8), (1, 12, 1 + (k * 5) % 9),
                            (10, 100, 1 + (k * 2) % 7)]
                for period in ("1H", "2H"):
                    clock = 0
                    for event_type, sub_type, count in patterns:
                        for n in range(count):
                            event_id += 1
                            clock += 7
                            x = 80 if n % 10 < k else 30
                            y = 12 if n % 10 < (k * 3) % 10 else 48
                            sub = 80 if event_type == 8 and n % 16 < k else sub_type
                            # A and B differ only in execution tags.
                            tags = [{"id": 1801 if n % 10 < (8 if team_id == 100 else 4) else 1802}]
                            events.append({"id": event_id, "matchId": match_id, "teamId": team_id,
                                           "playerId": player_id, "matchPeriod": period, "eventSec": clock,
                                           "eventId": event_type, "subEventId": sub,
                                           "positions": [{"x": x, "y": y}, {"x": min(100, x + 5), "y": y}],
                                           "tags": tags})
        matches.append({"wyId": match_id, "competitionId": 1, "seasonId": 1,
                        "status": "Played", "duration": "Regular", "teamsData": team_data})
    return matches, events, players, teams
