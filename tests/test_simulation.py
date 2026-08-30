import pytest

from factory_power import Equipment, simulate_day, summarize
from factory_power.integrations.carla_adapter import VehicleSample, charging_demand_proxy_kw
from factory_power.reliability import estimate_served_energy_availability


EQUIPMENT = (
    Equipment("critical-pump", 100, 0.8, True),
    Equipment("fan", 50, 0.6),
)


def test_profile_is_reproducible_and_complete():
    first = simulate_day(EQUIPMENT, seed=7)
    second = simulate_day(EQUIPMENT, seed=7)
    assert first == second
    assert len(first) == 96
    assert all(point.demand_kw >= point.critical_kw for point in first)


def test_summary_reports_negative_margin_when_capacity_is_insufficient():
    metrics = summarize(simulate_day(EQUIPMENT), firm_capacity_kw=50)
    assert metrics["peak_demand_kw"] > 50
    assert metrics["minimum_reserve_margin_kw"] < 0
    assert 0 < metrics["load_factor"] <= 1


def test_reliability_is_bounded():
    value = estimate_served_energy_availability(
        simulate_day(EQUIPMENT),
        source_capacities_kw=(100, 100),
        source_unavailability=(0.05, 0.05),
        trials=1_000,
        seed=3,
    )
    assert 0 <= value <= 1


def test_carla_proxy_is_bounded():
    value = charging_demand_proxy_kw(VehicleSample(35, 8), maximum_kw=120)
    assert value == pytest.approx(120)
