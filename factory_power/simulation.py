"""Deterministic load-profile calculations with explicit engineering units."""

from __future__ import annotations

from dataclasses import dataclass
from math import pi, sin
from random import Random
from statistics import fmean
from typing import Iterable, Sequence


@dataclass(frozen=True)
class Equipment:
    name: str
    rated_kw: float
    demand_factor: float
    critical: bool = False

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("equipment name must not be empty")
        if self.rated_kw < 0:
            raise ValueError("rated_kw must be non-negative")
        if not 0 <= self.demand_factor <= 1:
            raise ValueError("demand_factor must be between 0 and 1")


@dataclass(frozen=True)
class LoadSnapshot:
    minute: int
    demand_kw: float
    critical_kw: float


def _shift_factor(minute: int) -> float:
    hour = minute / 60
    if 6 <= hour < 14:
        base = 1.00
    elif 14 <= hour < 22:
        base = 0.88
    else:
        base = 0.62
    return base + 0.025 * sin(2 * pi * hour / 24)


def simulate_day(
    equipment: Iterable[Equipment],
    *,
    interval_minutes: int = 15,
    seed: int = 0,
    variability: float = 0.03,
) -> list[LoadSnapshot]:
    """Return a seeded 24-hour active-power profile in kW."""
    items = tuple(equipment)
    if not items:
        raise ValueError("at least one equipment item is required")
    if interval_minutes <= 0 or 1_440 % interval_minutes:
        raise ValueError("interval_minutes must divide 1440 exactly")
    if not 0 <= variability <= 0.25:
        raise ValueError("variability must be between 0 and 0.25")

    normal_kw = sum(item.rated_kw * item.demand_factor for item in items)
    critical_kw = sum(
        item.rated_kw * item.demand_factor for item in items if item.critical
    )
    random = Random(seed)
    profile: list[LoadSnapshot] = []

    for minute in range(0, 1_440, interval_minutes):
        operating = _shift_factor(minute)
        perturbation = 1 + random.uniform(-variability, variability)
        profile.append(
            LoadSnapshot(
                minute=minute,
                demand_kw=normal_kw * operating * perturbation,
                critical_kw=critical_kw * operating,
            )
        )
    return profile


def summarize(
    profile: Sequence[LoadSnapshot], *, firm_capacity_kw: float
) -> dict[str, float]:
    """Calculate auditable demand KPIs for a profile."""
    if not profile:
        raise ValueError("profile must not be empty")
    if firm_capacity_kw <= 0:
        raise ValueError("firm_capacity_kw must be positive")

    demand = [point.demand_kw for point in profile]
    peak = max(demand)
    average = fmean(demand)
    return {
        "peak_demand_kw": peak,
        "average_demand_kw": average,
        "load_factor": average / peak if peak else 0.0,
        "minimum_reserve_margin_kw": firm_capacity_kw - peak,
        "critical_peak_kw": max(point.critical_kw for point in profile),
    }
