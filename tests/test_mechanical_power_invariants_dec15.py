"""Mechanical power relation: P = tau * 2*pi*rpm/60."""
import math
import pytest
from engitest.calculations import mechanical_power_from_torque

def test_reference_and_linear_scaling():
    reference = mechanical_power_from_torque(100, 60)
    assert reference == pytest.approx(200 * math.pi)
    assert mechanical_power_from_torque(200, 60) == pytest.approx(2 * reference)
    assert mechanical_power_from_torque(100, 120) == pytest.approx(2 * reference)

@pytest.mark.parametrize("torque,rpm", [(0, 0), (0, 1500), (50, 0)])
def test_zero_torque_or_speed_produces_zero_shaft_power(torque, rpm):
    assert mechanical_power_from_torque(torque, rpm) == 0

@pytest.mark.parametrize("torque,rpm", [(True, 60), (100, False), (-1, 60), (100, -1), (float("nan"), 60), (100, float("inf"))])
def test_invalid_mechanical_power_inputs_are_rejected(torque, rpm):
    with pytest.raises(ValueError):
        mechanical_power_from_torque(torque, rpm)