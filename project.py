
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
    """Check whether the temperature and unit are valid."""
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
    """Perform the correct temperature conversion."""
    if not validate_temperature(temperature, from_unit):
        raise ValueError("Invalid temperature.")

    if to_unit not in ("C", "F", "K"):
        raise ValueError("Invalid temperature unit.")

    if from_unit == to_unit:
        return temperature

    elif from_unit == "C" and to_unit == "F":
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
    """Display the temperature to two decimal places."""
    if unit == "K":
        return f"{temperature:.2f} K"

    return f"{temperature:.2f} °{unit}"


def main():
    """Allow the user to convert temperatures or exit."""
    print("Welcome to TempConvert!")

    while True:
        print("\n--- Temperature Converter ---")
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        print("3. Celsius to Kelvin")
        print("4. Kelvin to Celsius")
        print("5. Fahrenheit to Kelvin")
        print("6. Kelvin to Fahrenheit")
        print("7. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "7":
            print("Thank you for using TempConvert!")
            break

        conversions = {
            "1": ("C", "F"),
            "2": ("F", "C"),
            "3": ("C", "K"),
            "4": ("K", "C"),
            "5": ("F", "K"),
            "6": ("K", "F")
        }

        if choice not in conversions:
            print("Please choose a number from 1 to 7.")
            continue

        try:
            temperature = float(input("Enter temperature: "))

            from_unit, to_unit = conversions[choice]

            result = convert_temperature(
                temperature, from_unit, to_unit
            )

            print("Original:", format_result(
                temperature, from_unit
            ))

            print("Converted:", format_result(
                result, to_unit
            ))

        except ValueError as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
