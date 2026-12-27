"""Run with: python -m engine.demo

All values and player names here are fictional teaching examples.
"""

from engine.player_dna import PlayerWindow, RawCounts, build_player_dna


def make_example(player_id: str, successes: int):
    window = PlayerWindow(
        player_id=player_id,
        window_id=f"{player_id}-demo",
        competition="Fictional league",
        season="Demo",
        team="Fictional team",
        source_id="synthetic-teaching-example-v1",
        minutes=900,
    )
    return build_player_dna(
        window,
        RawCounts(
            take_on_attempts=50,
            take_ons_succeeded=successes,
            pass_attempts=400,
            progressive_pass_attempts=60,
        ),
    )


def main() -> None:
    a = make_example("Player A", 40)
    b = make_example("Player B", 20)
    print("Fictional teaching profiles — not real player data")
    print(f"{'Feature':<30} {'Pillar':<12} {'Player A':>10} {'Player B':>10}")

    for feature in a.features:
        other = b.get(feature.spec.id)
        first = "N/A" if feature.value is None else f"{feature.value:.2f}"
        second = "N/A" if other.value is None else f"{other.value:.2f}"
        print(f"{feature.spec.id:<30} {feature.spec.pillar.value:<12} {first:>10} {second:>10}")

    print("\nBoth attempt 5 take-ons per 90; their success rates are 80% and 40%.")
    print("This separates behaviour from observed execution; it does not prove complete style similarity.")


if __name__ == "__main__":
    main()
