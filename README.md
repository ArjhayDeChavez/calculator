# Calculator Project

A comprehensive command-line calculator application written in Python, providing various mathematical calculations through an interactive menu interface.

## Features

- **Parity Check**: Determine if a number is even or odd
- **Prime Check**: Test whether a number is prime
- **Factorial Calculator**: Compute factorial of non-negative integers
- **Simple Calculator**: Basic arithmetic operations (addition, subtraction, multiplication, division)
- **Geometric Calculator**: Calculate area, perimeter, and volume for various shapes:
  - Circle (area, circumference)
  - Rectangle (area, perimeter)
  - Triangle (area)
  - Square (area, perimeter)
  - Cone (volume)
  - Cylinder (volume)
  - Sphere (volume)
  - Pyramid (volume)
- **Trigonometric Calculator**: Compute sine, cosine, tangent, cosecant, secant, and cotangent
- **Power and Root Calculator**: Handle powers, square roots, cube roots, and nth roots
- **Statistics Calculator**: Analyze datasets for mean, median, mode, standard deviation, sum, count, min/max

## Requirements

- Python 3.6 or higher
- Standard library modules: `sys`, `math`, `statistics`

## Installation

1. Clone or download the repository
2. Ensure Python 3.6+ is installed on your system

## Usage

Run the calculator from the command line:

```bash
python main.py
```

Follow the on-screen menu to select the desired calculator type. Each calculator provides interactive prompts for input and displays results clearly.

### Example Usage

```
--- Main Menu ---
1. Parity Check
2. Prime Check
3. Factorial Calculator
4. Simple Calculator
5. Geometric Calculator
6. Trigonometric Calculator
7. Power and Root Calculator
8. Statistics Calculator
9. Exit

Select an option (1-9): 4

--- Simple Calculator ---
Enter the first number: 10
Enter the second number: 5
Enter the operation (+, -, *, /): +
Result: 15.0
```

## Error Handling

The application includes robust input validation and error handling:
- Invalid number inputs are caught and re-prompted
- Division by zero is prevented
- Statistical calculations handle edge cases (e.g., single data points)
- Trigonometric functions properly handle undefined values

## Contributing

Feel free to submit issues or pull requests for improvements and bug fixes.

## License

This project is open source and available under the MIT License.