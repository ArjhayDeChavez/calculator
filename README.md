# Calculator Project

A comprehensive command-line calculator application written in Python, providing various mathematical calculations through an interactive menu interface.

## Project Introduction

This **Multi-Purpose Calculator** is a feature-rich Python application designed to handle a wide range of mathematical operations beyond basic arithmetic. Whether you need to analyze statistical data, perform matrix operations, convert between time units, or explore advanced mathematical functions, this calculator provides an intuitive, user-friendly interface for all your computational needs.

### Key Highlights:
- **Multi-functional**: 10+ specialized calculators in one application
- **Professional Code Architecture**: Uses modern Python practices including dispatch dictionaries, higher-order functions, and modular design
- **Robust Input Validation**: Handles edge cases and invalid inputs gracefully
- **Cross-platform Compatible**: Works seamlessly on Windows, macOS, and Linux
- **Interactive CLI**: Clean, organized menu system with easy navigation

### Who Is This For?
- Students learning mathematics, statistics, and programming
- Professionals needing quick mathematical computations
- Developers practicing Python best practices
- Anyone who needs more than a basic calculator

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
- **Time Calculator**: Convert between time units and perform basic time arithmetic
- **Matrix Calculator**: Perform matrix addition, subtraction, multiplication, and transposition

## Requirements

- Python 3.6 or higher
- Standard library modules: `sys`, `math`, `statistics`, `os`, `subprocess`

## Installation

1. Clone or download the repository:
   ```bash
   git clone <repository-url>
   cd python_projects/calculator
   ```

2. Ensure Python 3.6+ is installed on your system:
   ```bash
   python --version
   ```

3. No external dependencies required - the calculator uses only Python's standard library.

## Usage

Run the calculator from the command line:

```bash
python main.py
```

The application will display an interactive main menu. Use the number keys (1-11) to select different calculators or operations. Each calculator provides clear, step-by-step prompts for input and displays results with appropriate formatting.

### Quick Start:
1. Run `python main.py`
2. Select an option from the menu (1-10)
3. Follow the on-screen prompts for input
4. View calculated results
5. Choose to perform another calculation or return to main menu
6. Select option 11 to exit the program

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
9. Time Calculator
10. Matrix Calculator
11. Exit

Select an option (1-11): 4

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
- Statistical calculations handle edge cases (e.g., single data points, multiple modes)
- Trigonometric functions properly handle undefined values
- Matrix operations validate dimension compatibility
- Time calculations show warnings for negative results
- Graceful handling of keyboard interrupts (Ctrl+C)

## Code Architecture & Best Practices

This project demonstrates professional Python development patterns:

- **Modular Design**: Each calculator is a separate function for maintainability
- **Dispatch Dictionary**: Uses dictionary-based function dispatch instead of long if/elif chains
- **DRY Principle**: Reusable `continue_prompt()` function eliminates code duplication
- **Input Validation**: Centralized `get_number()` function with min/max constraints
- **Top-level Functions**: Arithmetic operations extracted as standalone functions for reusability
- **Subprocess Best Practice**: Uses modern `subprocess` module instead of deprecated `os.system()`
- **Cross-platform CLI**: Clear screen function compatible with Windows and Unix-like systems
- **Improved Stats Handling**: Uses `multimode()` to safely handle multiple modes in datasets

## Contributing

Feel free to submit issues or pull requests for improvements and bug fixes.

## License

This project is open source and available under the MIT License.