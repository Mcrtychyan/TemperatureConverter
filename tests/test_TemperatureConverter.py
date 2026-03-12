import pytest
from src.TemperatureConverter import TemperatureConverter


@pytest.fixture
def converter():
    return TemperatureConverter()


def test_celsius_to_fahrenheit_zero_returns_32(converter):
    result = converter.celsius_to_fahrenheit(0)

    assert result == 32


def test_celsius_to_fahrenheit_100_returns_212(converter):
    result = converter.celsius_to_fahrenheit(100)
    assert result == 212


def test_celsius_to_fahrenheit_negative_40_returns_negative_40(converter):
    result = converter.celsius_to_fahrenheit(-40)  # ✅ -40
    assert result == -40


def test_celsius_to_fahrenheit_none_raises_value_error(converter):
    with pytest.raises(ValueError):
        converter.celsius_to_fahrenheit(None)
