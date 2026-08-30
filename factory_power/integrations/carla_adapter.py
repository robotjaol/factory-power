"""Translate CARLA telemetry into a bounded charging-demand planning proxy."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class VehicleSample:
    speed_mps: float
    acceleration_mps2: float


def charging_demand_proxy_kw(
    sample: VehicleSample,
    *,
    efficiency: float = 0.88,
    maximum_kw: float = 350.0,
) -> float:
    """Return a non-control, screening-level charging-demand proxy."""
    if sample.speed_mps < 0:
        raise ValueError("speed_mps must be non-negative")
    if not 0 < efficiency <= 1:
        raise ValueError("efficiency must be in (0, 1]")
    if maximum_kw <= 0:
        raise ValueError("maximum_kw must be positive")

    rolling_kw = 0.22 * sample.speed_mps
    acceleration_kw = max(sample.acceleration_mps2, 0.0) * sample.speed_mps * 0.35
    return min((rolling_kw + acceleration_kw) / efficiency, maximum_kw)


def connect(host: str = "127.0.0.1", port: int = 2000, timeout_s: float = 5.0):
    """Create a CARLA client without changing simulator state."""
    try:
        import carla
    except ImportError as exc:
        raise RuntimeError("Install the matching CARLA Python package first") from exc

    client = carla.Client(host, port)
    client.set_timeout(timeout_s)
    return client
