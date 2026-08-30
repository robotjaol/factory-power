# Factory Power Engineering Lab

An open, reproducible workspace for early-stage industrial power-system studies. It combines a documented pre-FEED reference case with a small Python simulation package for load profiling, capacity margins, and reliability experiments. An optional CARLA adapter demonstrates how synthetic fleet telemetry can be translated into an auxiliary charging-demand signal.

> [!WARNING]
> The calculations in this repository are screening-level estimates, not construction documents. Protection settings, arc-flash boundaries, hazardous-area classification, grounding, conductor sizing, and equipment selection require site data and review by licensed engineers.

## Scope

| Track | Purpose | Deliverable |
| --- | --- | --- |
| Engineering study | reference architecture for a medium industrial facility | `sistem_kelistrikan_industri.pdf` and `.docx` |
| Load simulation | reproducible 24-hour demand and reserve-margin scenarios | `factory_power/simulation.py` |
| Reliability | Monte Carlo estimate of served-energy availability | `factory_power/reliability.py` |
| Mobility integration | optional CARLA telemetry-to-load example | `factory_power/integrations/carla_adapter.py` |

The bundled study uses an indicative 12.8 MW connected-load case and a dual-transformer concept. These values are scenario inputs, not recommendations for a real facility.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -e ".[dev]"
factory-power-sim --seed 42
pytest
```

The CLI prints a compact summary containing the peak demand, average demand, load factor, minimum reserve margin, and reliability estimate.

## Data flow

```mermaid
flowchart LR
    E[Equipment portfolio] --> L[Load-profile simulator]
    S[Shift and scenario assumptions] --> L
    L --> K[Demand KPIs]
    O[Source outage assumptions] --> R[Reliability Monte Carlo]
    L --> R
    C[Optional CARLA telemetry] --> A[Charging-demand adapter]
    A --> L
```

## Python API

```python
from factory_power import Equipment, simulate_day, summarize

equipment = [
    Equipment("process-pumps", rated_kw=2_000, demand_factor=0.85, critical=True),
    Equipment("compressors", rated_kw=2_250, demand_factor=0.80, critical=True),
    Equipment("utilities", rated_kw=900, demand_factor=0.70),
]

profile = simulate_day(equipment, interval_minutes=15, seed=42)
metrics = summarize(profile, firm_capacity_kw=6_000)
print(metrics)
```

The model is intentionally transparent:

- demand factors are validated in the closed interval 0–1;
- a shift curve and seeded random variation create a deterministic test scenario;
- critical loads are reported separately;
- reserve margin is measured against an explicit firm-capacity input;
- no result is silently promoted to a protection or equipment rating.

## CARLA integration

CARLA is optional and is not installed with the base package. The adapter consumes generic speed and acceleration samples, then calculates a bounded charging-demand proxy for planning exercises. It does not control vehicles.

```bash
python -m pip install -e ".[carla]"
```

CARLA distributes Python packages by simulator release and platform, so pin the matching package or wheel in your own environment. See `factory_power/integrations/carla_adapter.py` for the narrow integration boundary.

## Engineering workflow

1. Define the equipment register, operating modes, diversity assumptions, and critical-load classes.
2. Run the load profile and inspect peak demand, load factor, and reserve margin.
3. Run sensitivity cases for shifts, demand factors, outages, and future electrification.
4. Reconcile screening results with a validated one-line diagram and vendor data.
5. Perform load-flow, short-circuit, motor-starting, protection-coordination, harmonic, grounding, and arc-flash studies in qualified engineering tools.
6. Record assumptions, reviewers, revisions, and acceptance criteria.

## Repository layout

```text
factory_power/                   simulation package
  simulation.py                 load profile and KPI calculations
  reliability.py                seeded Monte Carlo model
  cli.py                        command-line example
  integrations/carla_adapter.py optional telemetry boundary
tests/                          regression tests
sistem_kelistrikan_industri.*   reference pre-FEED study
pyproject.toml                  package metadata
```

## Assumptions and limitations

- The model is quasi-static; it does not solve AC power flow or transient behaviour.
- Demand factors are scenario assumptions, not measured diversity curves.
- The reliability model treats source outages independently and does not model common-cause failures.
- The CARLA proxy is useful for data-pipeline testing only.
- Cost, standards, and regulatory references must be revalidated for the project location and current issue dates.

## Contributing

Contributions should include a reproducible scenario, tests for changed calculations, units on every engineering value, and a short note describing assumptions. Avoid proprietary site data and redact sensitive infrastructure details.

## License

MIT — see [LICENSE](LICENSE). The PDF and DOCX reference study remain subject to the same repository license unless stated otherwise.
