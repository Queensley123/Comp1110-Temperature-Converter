
import math


def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def celsius_to_kelvin(celsius):
    """Convert Celsius to Kelvin."""
    return celsius + 273.15


def kelvin_to_celsius(kelvin):
    """Convert Kelvin to Celsius."""
    return kelvin - 273.15


def fahrenheit_to_kelvin(fahrenheit):
    """Convert Fahrenheit to Kelvin."""
    return celsius_to_kelvin(
        fahrenheit_to_celsius(fahrenheit)
    )


def kelvin_to_fahrenheit(kelvin):
    """Convert Kelvin to Fahrenheit."""
    return celsius_to_fahrenheit(
        kelvin_to_celsius(kelvin)
    )


def validate_temperature(temperature, unit):
    """Check whether a temperature and its unit are valid."""
    if not isinstance(temperature, (int, float)):
        return False

    if not math.isfinite(temperature):
        return False

    if unit == "C":
        return temperature >= -273.15
    elif unit == "F":
        return temperature >= -459.67
    elif unit == "K":
        return temperature >= 0
    else:
        return False


def convert_temperature(temperature, from_unit, to_unit):
    """Convert a temperature between supported units."""
    if not validate_temperature(temperature, from_unit):
        raise ValueError("Invalid temperature.")

    if to_unit not in ("C", "F", "K"):
        raise ValueError("Invalid temperature unit.")

    if from_unit == to_unit:
        return temperature

    if from_unit == "C" and to_unit == "F":
        return celsius_to_fahrenheit(temperature)

    elif from_unit == "F" and to_unit == "C":
        return fahrenheit_to_celsius(temperature)

    elif from_unit == "C" and to_unit == "K":
        return celsius_to_kelvin(temperature)

    elif from_unit == "K" and to_unit == "C":
        return kelvin_to_celsius(temperature)

    elif from_unit == "F" and to_unit == "K":
        return fahrenheit_to_kelvin(temperature)

    elif from_unit == "K" and to_unit == "F":
        return kelvin_to_fahrenheit(temperature)


def format_result(temperature, unit):
    """Format the result to two decimal places."""
    if unit == "K":
        return f"{temperature:.2f} K"

    return f"{temperature:.2f} °{unit}"


def main():
    """Run the interactive temperature converter."""
    print("Welcome to TempConvert!")
    print("C - Celsius")
    print("F - Fahrenheit")
    print("K - Kelvin")

    while True:
        user_input = input(
            "\nEnter temperature (or Q to quit): "
        ).strip()

        if user_input.upper() == "Q":
            print("Thank you for using TempConvert!")
            break

        try:
            temperature = float(user_input)

            from_unit = input(
                "Convert from (C/F/K): "
            ).strip().upper()

            to_unit = input(
                "Convert to (C/F/K): "
            ).strip().upper()

            result = convert_temperature(
                temperature, from_unit, to_unit
            )

            print("Result:", format_result(result, to_unit))

        except ValueError as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
