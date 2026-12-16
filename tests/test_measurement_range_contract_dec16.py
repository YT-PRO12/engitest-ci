import pytest
from dataclasses import FrozenInstanceError
from engitest.calculations import MeasurementRange


def test_range_includes_both_boundaries_and_interior_values():
    limits = MeasurementRange(-5, 5)
    assert limits.contains(-5)
    assert limits.contains(0)
    assert limits.contains(5)
    assert not limits.contains(-5.0001)
    assert not limits.contains(5.0001)


def test_range_contract_cannot_be_mutated_after_construction():
    limits = MeasurementRange(0, 100)
    with pytest.raises(FrozenInstanceError):
        limits.minimum = -1


@pytest.mark.parametrize("value", [True, False, float("nan"), float("inf"), -float("inf"), "10", None])
def test_contains_rejects_nonfinite_or_non_numeric_measurements(value):
    with pytest.raises(ValueError):
        MeasurementRange(0, 100).contains(value)