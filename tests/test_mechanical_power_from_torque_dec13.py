"""Shaft power uses torque in N·m and rotational speed in RPM."""
import math
import pytest

from engitest.calculations import mechanical_power_from_torque


def test_reference_mechanical_power():
    assert mechanical_power_from_torque(100, 60) == pytest.approx(2 * math.pi * 100)


def test_power_scales_linearly_with_torque_and_rpm():
    baseline = mechanical_power_from_torque(10, 30)
    assert mechanical_power_from_torque(20, 30) == pytest.approx(2 * baseline)
    assert mechanical_power_from_torque(10, 60) == pytest.approx(2 * baseline)


def test_zero_torque_or_speed_produces_zero_power():
    assert mechanical_power_from_torque(0, 300) == 0
    assert mechanical_power_from_torque(20, 0) == 0


@pytest.mark.parametrize("torque,rpm", [(-1, 10), (10, -1), (True, 10), (10, float("nan")), (10, float("inf"))])
def test_invalid_mechanical_inputs_are_rejected(torque, rpm):
    with pytest.raises(ValueError):
        mechanical_power_from_torque(torque, rpm)
