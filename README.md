# TempConvert

#### Interactive app: [Insert Google AI Studio app URL]

#### Individual Project: Queensley Okorie - COMP 1110, Fall 2026

#### Repository: [Insert GitHub repository URL]

## Description

TempConvert is an app written in Python that helps the user to change the temperature from Celsius, Fahrenheit and Kelvin. Temperature conversions are used in everyday life when travelling, cooking, looking at the weather and doing some science equations. This application allows the user to change the temperature without having to know what the actual maths formula is.

All the user does is put in the temperature, choose which type of temperature it is and then choose what they want to change it into. The program will then work out the answer and give it back to the user to 2 decimal places.

If the user puts in something incorrect like letters or a wrong temp type or below absolute zero then the program will give an error message rather than crash. This program is aimed at students, travellers and anyone else that wants a simple but effective way of converting temperatures.

## The files

**project.py** - Contains the main function and nine additional functions used to perform temperature conversions, validate inputs, and display results.

The six temperature conversion functions are `celsius_to_fahrenheit()`, `fahrenheit_to_celsius()`, `celsius_to_kelvin()`, `kelvin_to_celsius()`, `fahrenheit_to_kelvin()`, and `kelvin_to_fahrenheit()`. Each function uses a mathematical formula to convert a temperature from one unit to another.

The `validate_temperature()` function checks whether the temperature and unit entered by the user are valid. The `convert_temperature()` function selects the correct conversion function based on the units entered. Lastly, the `format_result()` function formats the converted temperature to two decimal places.

The `main()` function combines these functions and allows the user to interact with the program.

**test_project.py** - Contains nine pytest functions, one for each of the nine functions in `project.py`. These tests check for correct calculations, invalid inputs, temperatures below absolute zero, and correct result formatting.

**requirements.txt** - Contains pytest, which is used for testing. No external libraries are required for the temperature calculations.

## Design decisions

Separate functions were used for each temperature conversion because each conversion requires a different mathematical formula. Instead of putting all the calculations inside the main function, separating them makes the program easier to understand, maintain, and test individually.

Conditional statements were used to determine which conversion function should be called based on the temperature units selected by the user.

One possible problem is that users may enter an invalid temperature or a temperature below absolute zero. To prevent the program from crashing or returning an invalid result, the `validate_temperature()` function was included to check the input before performing the conversion.

The results are formatted to two decimal places to make them easier to read. A database was not necessary because the application performs calculations directly using the information entered by the user.

## How to run it

```bash
pip install -r requirements.txt
python3 project.py
```

## How to run the tests

```bash
pytest test_project.py
```

## Known limitations

The application only supports Celsius, Fahrenheit, and Kelvin. Other temperature units, such as Rankine, are not supported.

The application does not save previous temperature conversions or provide real-time weather information. Results are displayed to two decimal places, which may not be precise enough for certain scientific calculations.

## Individual contributions

Queensley Okorie - Individual project covering `celsius_to_fahrenheit()`, `fahrenheit_to_celsius()`, `celsius_to_kelvin()`, `kelvin_to_celsius()`, `fahrenheit_to_kelvin()`, `kelvin_to_fahrenheit()`, `validate_temperature()`, `convert_temperature()`, `format_result()`, `main()`, corresponding pytest tests, and project documentation, with AI assistance as disclosed below.

## Sources

Course notes and assignments.

[https://www.python.org/](https://www.python.org/)

[https://docs.pytest.org/](https://docs.pytest.org/)

ChatGPT was used to assist with project planning, Python code, testing, and documentation.

Google AI Studio is the planned platform for generating the interactive application.
