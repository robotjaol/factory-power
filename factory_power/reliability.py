"""Small seeded Monte Carlo model for screening-level availability studies."""

from __future__ import annotations

from random import Random
from typing import Sequence

from .simulation import LoadSnapshot


def estimate_served_energy_availability(
    profile: Sequence[LoadSnapshot],
    *,
    source_capacities_kw: Sequence[float],
    source_unavailability: Sequence[float],
    trials: int = 10_000,
    seed: int = 0,
) -> float:
    """Estimate the served-demand fraction under independent source outages."""
    if not profile:
        raise ValueError("profile must not be empty")
    if len(source_capacities_kw) != len(source_unavailability) or not source_capacities_kw:
        raise ValueError("source capacity and unavailability arrays must have equal length")
    if trials <= 0:
        raise ValueError("trials must be positive")
    if any(capacity < 0 for capacity in source_capacities_kw):
        raise ValueError("source capacities must be non-negative")
    if any(not 0 <= rate <= 1 for rate in source_unavailability):
        raise ValueError("unavailability values must be between 0 and 1")

    random = Random(seed)
    served = 0.0
    requested = 0.0
    for _ in range(trials):
        point = profile[random.randrange(len(profile))]
        available = sum(
            capacity
            for capacity, outage_rate in zip(source_capacities_kw, source_unavailability)
            if random.random() >= outage_rate
        )
        requested += point.demand_kw
        served += min(point.demand_kw, available)
    return served / requested if requested else 1.0
