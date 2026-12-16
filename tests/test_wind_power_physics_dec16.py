import pytest
from engitest.calculations import wind_power


def test_power_is_linear_in_air_density_and_power_coefficient():
    reference = wind_power(12, 35, air_density_kg_m3=1.2, power_coefficient=0.25)
    assert wind_power(12, 35, air_density_kg_m3=2.4, power_coefficient=0.25) == pytest.approx(2 * reference)
    assert wind_power(12, 35, air_density_kg_m3=1.2, power_coefficient=0.5) == pytest.approx(2 * reference)


def test_betz_limit_is_inclusive_but_values_above_it_are_rejected():
    assert wind_power(8, 20, power_coefficient=16 / 27) > 0
    with pytest.raises(ValueError, match="Betz limit|0..16/27"):
        wind_power(8, 20, power_coefficient=16 / 27 + 1e-12)


def test_zero_density_is_rejected_even_when_speed_is_zero():
    with pytest.raises(ValueError):
        wind_power(0, 20, air_density_kg_m3=0)