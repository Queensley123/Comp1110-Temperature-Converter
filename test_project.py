
import pytest

from project import (
    celsius_to_fahrenheit,
    fahrenheit_to_celsius,
    celsius_to_kelvin,
    kelvin_to_celsius,
    fahrenheit_to_kelvin,
    kelvin_to_fahrenheit,
    validate_temperature,
    convert_temperature,
    format_result,
)


def test_celsius_to_fahrenheit():
    """Check Celsius to Fahrenheit conversion."""
    assert celsius_to_fahrenheit(0) == 32
    assert celsius_to_fahrenheit(100) == 212
    assert celsius_to_fahrenheit(25) == 77
    assert celsius_to_fahrenheit(-40) == -40


def test_fahrenheit_to_celsius():
    """Check Fahrenheit to Celsius conversion."""
    assert fahrenheit_to_celsius(32) == 0
    assert fahrenheit_to_celsius(212) == 100
    assert fahrenheit_to_celsius(77) == 25
    assert fahrenheit_to_celsius(-40) == -40


def test_celsius_to_kelvin():
    """Check Celsius to Kelvin conversion."""
    assert celsius_to_kelvin(0) == pytest.approx(273.15)
    assert celsius_to_kelvin(100) == pytest.approx(373.15)
    assert celsius_to_kelvin(-273.15) == 0


def test_kelvin_to_celsius():
    """Check Kelvin to Celsius conversion."""
    assert kelvin_to_celsius(273.15) == 0
    assert kelvin_to_celsius(373.15) == pytest.approx(100)
    assert kelvin_to_celsius(0) == pytest.approx(-273.15)


def test_fahrenheit_to_kelvin():
    """Check Fahrenheit to Kelvin conversion."""
    assert fahrenheit_to_kelvin(32) == pytest.approx(273.15)
    assert fahrenheit_to_kelvin(212) == pytest.approx(373.15)
    assert fahrenheit_to_kelvin(-459.67) == pytest.approx(0)


def test_kelvin_to_fahrenheit():
    """Check Kelvin to Fahrenheit conversion."""
    assert kelvin_to_fahrenheit(273.15) == pytest.approx(32)
    assert kelvin_to_fahrenheit(373.15) == pytest.approx(212)
    assert kelvin_to_fahrenheit(0) == pytest.approx(-459.67)


def test_validate_temperature():
    """Check valid and invalid temperatures."""
    assert validate_temperature(25, "C") is True
    assert validate_temperature(32, "F") is True
    assert validate_temperature(100, "K") is True

    assert validate_temperature(-273.15, "C") is True
    assert validate_temperature(-459.67, "F") is True
    assert validate_temperature(0, "K") is True

    assert validate_temperature(-300, "C") is False
    assert validate_temperature(-500, "F") is False
    assert validate_temperature(-1, "K") is False
    assert validate_temperature("hello", "C") is False
    assert validate_temperature(25, "X") is False
    assert validate_temperature(float("inf"), "C") is False
    assert validate_temperature(float("nan"), "C") is False


def test_convert_temperature():
    """Check that the correct conversion is performed."""
    assert convert_temperature(0, "C", "F") == 32
    assert convert_temperature(32, "F", "C") == 0
    assert convert_temperature(0, "C", "K") == pytest.approx(273.15)
    assert convert_temperature(273.15, "K", "C") == 0
    assert convert_temperature(32, "F", "K") == pytest.approx(273.15)
    assert convert_temperature(273.15, "K", "F") == pytest.approx(32)
    assert convert_temperature(25, "C", "C") == 25

    with pytest.raises(ValueError):
        convert_temperature(-300, "C", "F")

    with pytest.raises(ValueError):
        convert_temperature(25, "C", "X")


def test_format_result():
    """Check that results are formatted correctly."""
    assert format_result(25, "C") == "25.00 °C"
    assert format_result(77, "F") == "77.00 °F"
    assert format_result(273.15, "K") == "273.15 K"
    assert format_result(25.1234, "C") == "25.12 °C"
    assert format_result(-40, "F") == "-40.00 °F"
