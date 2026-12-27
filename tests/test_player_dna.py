import unittest

from engine.player_dna import (
    Availability,
    FEATURES,
    Pillar,
    PlayerWindow,
    RawCounts,
    build_player_dna,
)


def window(minutes=900, player="example", position=None):
    return PlayerWindow(
        player_id=player,
        window_id=f"{player}-window",
        competition="Demo",
        season="2024/25",
        team="Demo team",
        source_id="synthetic-test-fixture",
        minutes=minutes,
        nominal_position=position,
    )


class PlayerDNATest(unittest.TestCase):
    def test_feature_ids_and_contract(self):
        self.assertEqual(len({spec.id for spec in FEATURES}), 11)
        profile = build_player_dna(window(), RawCounts())
        self.assertEqual(len(profile.features), 11)
        self.assertEqual(profile.schema_version, "0.1.0")
        with self.assertRaises(KeyError):
            profile.get("invented_attribute")

    def test_per_90_corrects_for_playing_time(self):
        one = build_player_dna(window(450), RawCounts(take_on_attempts=25))
        two = build_player_dna(window(900), RawCounts(take_on_attempts=50))
        for profile in (one, two):
            self.assertAlmostEqual(profile.get("take_ons_per_90").value, 5)

    def test_style_is_separate_from_execution(self):
        a = build_player_dna(window(player="a"), RawCounts(take_on_attempts=50, take_ons_succeeded=40))
        b = build_player_dna(window(player="b"), RawCounts(take_on_attempts=50, take_ons_succeeded=20))
        self.assertEqual(a.get("take_ons_per_90").spec.pillar, Pillar.STYLE)
        self.assertEqual(a.get("take_ons_per_90").value, b.get("take_ons_per_90").value)
        self.assertEqual(a.get("take_on_success_pct").spec.pillar, Pillar.LEVEL)
        self.assertAlmostEqual(a.get("take_on_success_pct").value, 80)
        self.assertAlmostEqual(b.get("take_on_success_pct").value, 40)

    def test_pass_shares_are_based_on_attempts(self):
        profile = build_player_dna(window(), RawCounts(
            pass_attempts=100,
            passes_completed=80,
            progressive_pass_attempts=20,
            through_ball_attempts=3,
        ))
        self.assertAlmostEqual(profile.get("pass_completion_pct").value, 80)
        self.assertAlmostEqual(profile.get("progressive_pass_share").value, 20)
        self.assertAlmostEqual(profile.get("through_ball_share").value, 3)
        self.assertEqual(profile.get("through_ball_share").spec.pillar, Pillar.RISK_PROXY)

    def test_zero_is_observed_not_missing(self):
        profile = build_player_dna(window(), RawCounts(shots=0))
        feature = profile.get("shots_per_90")
        self.assertEqual(feature.value, 0)
        self.assertEqual(feature.availability, Availability.OBSERVED)
        self.assertEqual(profile.get("pressures_per_90").availability, Availability.MISSING_INPUT)
        self.assertIsNone(profile.get("pressures_per_90").value)

    def test_zero_denominator_is_not_zero_success(self):
        profile = build_player_dna(window(), RawCounts(take_on_attempts=0, take_ons_succeeded=0))
        self.assertEqual(profile.get("take_ons_per_90").value, 0)
        self.assertIsNone(profile.get("take_on_success_pct").value)
        self.assertEqual(profile.get("take_on_success_pct").availability, Availability.NO_EXPOSURE)

    def test_no_playing_time(self):
        profile = build_player_dna(window(0), RawCounts(shots=0))
        self.assertEqual(profile.get("shots_per_90").availability, Availability.NO_EXPOSURE)
        self.assertIsNone(profile.get("shots_per_90").value)
        with self.assertRaises(ValueError):
            build_player_dna(window(0), RawCounts(shots=1))

    def test_invalid_input_rejected(self):
        for kwargs in (
            {"shots": -1},
            {"shots": True},
            {"pass_attempts": 2, "passes_completed": 3},
            {"pass_attempts": 2, "progressive_pass_attempts": 3},
            {"pass_attempts": 2, "through_ball_attempts": 3},
            {"take_on_attempts": 2, "take_ons_succeeded": 3},
            {"aerial_duels_attempted": 2, "aerial_duels_won": 3},
        ):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                RawCounts(**kwargs)
        for minutes in (-1, float("nan"), float("inf"), True):
            with self.subTest(minutes=minutes), self.assertRaises(ValueError):
                window(minutes)

    def test_provenance_and_exposure_retained(self):
        ctx = window(position="Winger")
        profile = build_player_dna(ctx, RawCounts(aerial_duels_attempted=10, aerial_duels_won=6))
        feature = profile.get("aerial_win_pct")
        self.assertEqual(profile.window, ctx)
        self.assertEqual(profile.window.source_id, "synthetic-test-fixture")
        self.assertEqual((feature.numerator, feature.denominator), (6, 10))
        self.assertAlmostEqual(feature.value, 60)

    def test_nominal_position_does_not_change_behaviour(self):
        counts = RawCounts(take_on_attempts=50)
        winger = build_player_dna(window(position="Winger"), counts)
        fullback = build_player_dna(window(position="Fullback"), counts)
        self.assertEqual(winger.features, fullback.features)


if __name__ == "__main__":
    unittest.main()
