import pytest
from performance import (OperatingPoint, theoretical_flow, actual_flow,
                         drive_torque, drive_power, hydraulic_power, total_efficiency)

OP = OperatingPoint(displacement=9.64, speed=1500, pressure=200)


def test_flow_matches_hand_calculation():
    assert theoretical_flow(OP) == pytest.approx(14.46, rel=1e-3)
    assert actual_flow(OP) == pytest.approx(13.45, rel=1e-3)


def test_torque_matches_hand_calculation():
    assert drive_torque(OP) == pytest.approx(36.10, rel=1e-3)


def test_power_out_is_less_than_power_in():
    assert hydraulic_power(OP) < drive_power(OP)


def test_total_efficiency_is_product_of_both():
    assert total_efficiency(OP) == pytest.approx(OP.eta_v * OP.eta_hm)


def test_double_speed_doubles_flow_but_not_torque():
    fast = OperatingPoint(displacement=9.64, speed=3000, pressure=200)
    assert actual_flow(fast) == pytest.approx(2 * actual_flow(OP))
    assert drive_torque(fast) == pytest.approx(drive_torque(OP))