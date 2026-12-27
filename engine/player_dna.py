"""Lesson 1: transform aggregate observations into interpretable features.

This module deliberately does not rank players, fit context adjustments, or
claim that a count is a complete description of tactical behaviour.
"""

from dataclasses import dataclass, fields
from enum import Enum
from math import isfinite


class Pillar(str, Enum):
    STYLE = "style"
    LEVEL = "level"
    RISK_PROXY = "risk_proxy"


class Availability(str, Enum):
    OBSERVED = "observed"
    MISSING_INPUT = "missing_input"
    NO_EXPOSURE = "no_exposure"


@dataclass(frozen=True)
class PlayerWindow:
    """One player in one defined observation window, not a career average."""

    player_id: str
    window_id: str
    competition: str
    season: str
    team: str
    source_id: str
    minutes: float
    nominal_position: str | None = None
    coach: str | None = None

    def __post_init__(self) -> None:
        for key in ("player_id", "window_id", "competition", "season", "team", "source_id"):
            value = getattr(self, key)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{key} must be a non-empty string")
        if (
            isinstance(self.minutes, bool)
            or not isinstance(self.minutes, (int, float))
            or not isfinite(self.minutes)
            or self.minutes < 0
        ):
            raise ValueError("minutes must be a finite, non-negative number")


@dataclass(frozen=True)
class RawCounts:
    """Harmonized event counts; None means unobserved, not zero.

    A provider adapter must establish consistent event definitions first.
    In particular, progressive_pass_attempts and through_ball_attempts
    are attempted passes, not a provider's count of completed passes.
    """

    shots: int | None = None
    pass_attempts: int | None = None
    passes_completed: int | None = None
    progressive_pass_attempts: int | None = None
    through_ball_attempts: int | None = None
    take_on_attempts: int | None = None
    take_ons_succeeded: int | None = None
    aerial_duels_attempted: int | None = None
    aerial_duels_won: int | None = None
    pressures: int | None = None
    progressive_carries: int | None = None

    def __post_init__(self) -> None:
        for field in fields(self):
            value = getattr(self, field.name)
            if value is not None and (type(value) is not int or value < 0):
                raise ValueError(f"{field.name} must be a non-negative integer or None")

        # A known subset cannot exceed its known parent count.
        for subset, total in (
            ("passes_completed", "pass_attempts"),
            ("progressive_pass_attempts", "pass_attempts"),
            ("through_ball_attempts", "pass_attempts"),
            ("take_ons_succeeded", "take_on_attempts"),
            ("aerial_duels_won", "aerial_duels_attempted"),
        ):
            a, b = getattr(self, subset), getattr(self, total)
            if a is not None and b is not None and a > b:
                raise ValueError(f"{subset} cannot exceed {total}")


@dataclass(frozen=True)
class FeatureSpec:
    """A documented transformation: numerator / denominator * scale."""

    id: str
    pillar: Pillar
    numerator: str
    denominator: str
    scale: float
    unit: str
    description: str


# This small, provisional catalogue is a teaching baseline, not the final
# scouting ontology. No feature weights are fitted or assumed here.
FEATURES: tuple[FeatureSpec, ...] = (
    FeatureSpec("shots_per_90", Pillar.STYLE, "shots", "minutes", 90, "per90",
                "Shot attempt frequency"),
    FeatureSpec("passes_per_90", Pillar.STYLE, "pass_attempts", "minutes", 90, "per90",
                "Passing involvement"),
    FeatureSpec("progressive_pass_share", Pillar.STYLE, "progressive_pass_attempts",
                "pass_attempts", 100, "percent", "Preference for progressive pass attempts"),
    FeatureSpec("take_ons_per_90", Pillar.STYLE, "take_on_attempts", "minutes", 90, "per90",
                "Frequency of attempting take-ons, regardless of success"),
    FeatureSpec("aerial_duels_per_90", Pillar.STYLE, "aerial_duels_attempted",
                "minutes", 90, "per90", "Frequency of competing for aerial balls"),
    FeatureSpec("pressures_per_90", Pillar.STYLE, "pressures", "minutes", 90, "per90",
                "Recorded pressure event frequency; provider definitions vary"),
    FeatureSpec("progressive_carries_per_90", Pillar.STYLE, "progressive_carries",
                "minutes", 90, "per90", "Recorded progressive carry frequency"),
    FeatureSpec("pass_completion_pct", Pillar.LEVEL, "passes_completed",
                "pass_attempts", 100, "percent", "Observed pass completion, not difficulty-adjusted quality"),
    FeatureSpec("take_on_success_pct", Pillar.LEVEL, "take_ons_succeeded",
                "take_on_attempts", 100, "percent", "Observed take-on success"),
    FeatureSpec("aerial_win_pct", Pillar.LEVEL, "aerial_duels_won",
                "aerial_duels_attempted", 100, "percent", "Observed aerial duel success"),
    FeatureSpec("through_ball_share", Pillar.RISK_PROXY, "through_ball_attempts",
                "pass_attempts", 100, "percent", "A directness proxy; not a validated measure of risk"),
)


@dataclass(frozen=True)
class FeatureValue:
    spec: FeatureSpec
    value: float | None
    numerator: int | None
    denominator: float | int | None
    availability: Availability


@dataclass(frozen=True)
class PlayerDNA:
    window: PlayerWindow
    features: tuple[FeatureValue, ...]
    schema_version: str = "0.1.0"

    def get(self, feature_id: str) -> FeatureValue:
        """Retrieve a feature by its stable identifier."""
        for feature in self.features:
            if feature.spec.id == feature_id:
                return feature
        raise KeyError(feature_id)


def build_player_dna(window: PlayerWindow, counts: RawCounts) -> PlayerDNA:
    """Build a reproducible feature profile without imputing unknown inputs."""
    if window.minutes == 0 and any(
        (getattr(counts, field.name) or 0) > 0 for field in fields(counts)
    ):
        raise ValueError("positive event counts require a positive observation duration")

    features: list[FeatureValue] = []
    for spec in FEATURES:
        numerator = getattr(counts, spec.numerator)
        denominator = (
            window.minutes
            if spec.denominator == "minutes"
            else getattr(counts, spec.denominator)
        )

        if numerator is None or denominator is None:
            status = Availability.MISSING_INPUT
            value = None
        elif denominator == 0:
            status = Availability.NO_EXPOSURE
            value = None
        else:
            status = Availability.OBSERVED
            value = numerator / denominator * spec.scale

        features.append(FeatureValue(spec, value, numerator, denominator, status))

    return PlayerDNA(window, tuple(features))
