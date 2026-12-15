"""Temperature unit conversions should round-trip finite physical values."""
import pytest
from engitest.calculations import temperature_conversion

@pytest.mark.parametrize("celsius", [-273.15, -100, -40, 0, 20, 100, 1000])
def test_celsius_fahrenheit_kelvin_roundtrip(celsius):
    fahrenheit = temperature_conversion(celsius, "C", "F")
    kelvin = temperature_conversion(celsius, "C", "K")
    assert temperature_conversion(fahrenheit, "F", "C") == pytest.approx(celsius, abs=1e-9)
    assert temperature_conversion(kelvin, "K", "C") == pytest.approx(celsius, abs=1e-9)

def test_absolute_zero_tolerance_is_applied_only_for_floating_roundoff():
    assert temperature_conversion(-273.15 - 5e-11, "C", "K") == pytest.approx(0, abs=1e-12)
    with pytest.raises(ValueError, match="absolute zero"):
        temperature_conversion(-273.150001, "C", "K")