"""Command-line demonstration for the reference industrial load portfolio."""

from __future__ import annotations

import argparse

from .reliability import estimate_served_energy_availability
from .simulation import Equipment, simulate_day, summarize


REFERENCE_EQUIPMENT = (
    Equipment("process-pumps", 2_000, 0.85, True),
    Equipment("compressors", 2_250, 0.80, True),
    Equipment("electric-heaters", 2_400, 0.90),
    Equipment("process-drives", 2_480, 0.80, True),
    Equipment("conveyors", 900, 0.70),
    Equipment("cooling", 1_320, 0.80, True),
    Equipment("buildings-and-auxiliaries", 1_450, 0.84),
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    profile = simulate_day(REFERENCE_EQUIPMENT, seed=args.seed)
    metrics = summarize(profile, firm_capacity_kw=15_000)
    availability = estimate_served_energy_availability(
        profile,
        source_capacities_kw=(10_000, 10_000),
        source_unavailability=(0.01, 0.01),
        seed=args.seed,
    )
    for name, value in metrics.items():
        print(f"{name}: {value:.3f}")
    print(f"served_energy_availability: {availability:.6f}")


if __name__ == "__main__":
    main()
