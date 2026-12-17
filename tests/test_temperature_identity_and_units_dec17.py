import pytest
from engitest.calculations import temperature_conversion


@pytest.mark.parametrize("value,unit", [(-40, "C"), (0, "C"), (37, "C"), (212, "F"), (273.15, "K")])
def test_same_unit_conversion_is_identity(value, unit):
    assert temperature_conversion(value, unit, unit) == pytest.approx(value)


def test_fahrenheit_roundtrip_preserves_values_near_freezing():
    for celsius in (-40, -18, 0, 1, 37, 100):
        fahrenheit = temperature_conversion(celsius, "C", "F")
        assert temperature_conversion(fahrenheit, "F", "C") == pytest.approx(celsius, abs=1e-10)


def test_below_absolute_zero_is_rejected_for_fahrenheit_input():
    with pytest.raises(ValueError, match="absolute zero"):
        temperature_conversion(-460, "F", "C")