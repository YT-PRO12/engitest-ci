import pytest
from engitest.calculations import controller_error


def test_absolute_error_is_direction_independent():
    assert controller_error(100, 95) == pytest.approx(5)
    assert controller_error(100, 105) == pytest.approx(5)
    assert controller_error(105, 100) == pytest.approx(100 * 5 / 105)


def test_scaling_both_readings_preserves_percentage_error():
    baseline = controller_error(1800, 1760)
    assert controller_error(18, 17.6) == pytest.approx(baseline)
    assert controller_error(18000, 17600) == pytest.approx(baseline)


def test_zero_reference_and_nonphysical_inputs_are_explicit():
    assert controller_error(0, 0) == 0
    with pytest.raises(ValueError, match="undefined"):
        controller_error(0, 0.01)
    with pytest.raises(ValueError):
        controller_error(True, 10)