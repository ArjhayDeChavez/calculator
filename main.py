import sys
import math
import os
import subprocess
from statistics import mean, median, multimode, stdev



def clear():
    subprocess.call("cls" if os.name == "nt" else "clear", shell=True)



def continue_prompt(message="Do another calculation? (y/n): "):
    return input(message).strip().lower() == "y"



def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        print("Error: Division by zero is not allowed.")
        return None
    return x / y



def get_number(prompt="Enter a number: ", min_value=None, max_value=None, num_type=float):
    while True:
        try:
            value = num_type(input(prompt).strip())
            if min_value is not None and value < min_value:
                print(f"Value must be at least {min_value}.")
                continue
            if max_value is not None and value > max_value:
                print(f"Value must be at most {max_value}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a valid number.")
        except (KeyboardInterrupt, EOFError):
            print("\nCalculation cancelled.")
            sys.exit()


def parity_check():
    print('\n--- Parity Check ---')
    num = get_number("Enter a number to check if it's even or odd: ", num_type=int)
    if num % 2 == 0:
        print(f"{num} is even.")
    else:
        print(f"{num} is odd.")


def prime_check():
    print('\n--- Prime Check ---')
    num = get_number("Enter a number to check if it's prime: ",min_value= 1 ,num_type=int)
    if num == 1:
        result = "neither prime nor composite."
    elif num == 2:
        result = "prime."
    else:
        limit = math.isqrt(num)
        for i in range(2, limit + 1):
            if num % i == 0:
                result = "composite."
                break
        else:
            result = "prime."
    print(f"{num} is {result}")

def factorial():
    print('\n--- Factorial Calculator ---')
    while True:
        num = get_number("Enter a non-negative integer to calculate its factorial: ", min_value=0, num_type=int)
        result = math.factorial(num)
        print(f"The factorial of {num} is: {result}")

        if not continue_prompt():
            print("Returning to main menu.")
            break
    
def simple_calculator():
    print('\n--- Simple Calculator ---')
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide
    }
    while True:
        num1 = get_number("Enter the first number: ")
        num2 = get_number("Enter the second number: ")
        operation = input("Enter the operation (+, -, *, /): ").strip()
        func = operations.get(operation)
        if not func:
            print("Invalid operation.")
            continue
        result = func(num1, num2)
        if result is not None:
            print(f"Result: {result}")
        if not continue_prompt():
            print("Returning to main menu.")
            break

def geometric_calculator():
    print('\n--- Geometric Calculator ---')
    print("1. Circle")
    print("2. Rectangle")
    print("3. Triangle")
    print("4. Square")
    print("5. Cone")
    print("6. Cylinder")
    print("7. Sphere")
    print("8. Pyramid")

    while True:
        choice = input("Select a shape (1-8): ").strip()
        if choice == "1":
            radius = get_number("Enter the radius of the circle: ", min_value=0)
            area = math.pi * radius ** 2
            circumference = 2 * math.pi * radius
            print(f"Area: {area:.2f}, Circumference: {circumference:.2f}")
        elif choice == "2":
            length = get_number("Enter the length of the rectangle: ", min_value=0)
            width = get_number("Enter the width of the rectangle: ", min_value=0)
            area = length * width
            perimeter = 2 * (length + width)
            print(f"Area: {area:.2f}, Perimeter: {perimeter:.2f}")
        elif choice == "3":
            base = get_number("Enter the base of the triangle: ", min_value=0)
            height = get_number("Enter the height of the triangle: ", min_value=0)
            area = 0.5 * base * height
            print(f"Area: {area:.2f}")
        elif choice == "4":
            side = get_number("Enter the side length of the square: ", min_value=0)
            area = side ** 2
            perimeter = 4 * side
            print(f"Area: {area:.2f}, Perimeter: {perimeter:.2f}")
        elif choice == "5":
            radius = get_number("Enter the radius of the cone's base: ", min_value=0)
            height = get_number("Enter the height of the cone: ", min_value=0)
            volume = (1/3) * math.pi * radius ** 2 * height
            print(f"Volume: {volume:.2f}")
        elif choice == "6":
            radius = get_number("Enter the radius of the cylinder's base: ", min_value=0)
            height = get_number("Enter the height of the cylinder: ", min_value=0)
            volume = math.pi * radius ** 2 * height
            print(f"Volume: {volume:.2f}")
        elif choice == "7":
            radius = get_number("Enter the radius of the sphere: ", min_value=0)
            volume = (4/3) * math.pi * radius ** 3
            print(f"Volume: {volume:.2f}")
        elif choice == "8":
            base_length = get_number("Enter the base length of the pyramid: ", min_value=0)
            height = get_number("Enter the height of the pyramid: ", min_value=0)
            volume = (1/3) * base_length ** 2 * height
            print(f"Volume: {volume:.2f}")
        else:
            print("Invalid choice. Please select a shape from 1 to 8.")
            continue
        if not continue_prompt():
            print("Returning to main menu.")
            break
    
def trigonometric_calculator():
    print('\n--- Trigonometric Calculator ---')
    print("1. Sine")
    print("2. Cosine")
    print("3. Tangent")
    print("4. Cosecant")
    print("5. Secant")
    print("6. Cotangent")

    while True:
        choice = input("Select a function (1-6): ").strip()
        angle = get_number("Enter the angle in degrees: ")
        radians = math.radians(angle)
        if choice == "1":
            result = math.sin(radians)
            print(f"sin({angle}°) = {result:.4f}")
        elif choice == "2":
            result = math.cos(radians)
            print(f"cos({angle}°) = {result:.4f}")
        elif choice == "3":
            result = math.tan(radians)
            print(f"tan({angle}°) = {result:.4f}")
        elif choice == "4":
            if math.sin(radians) == 0:
                print(f"csc({angle}°) = undefined")
            else:
                result = 1 / math.sin(radians)
                print(f"csc({angle}°) = {result:.4f}")
        elif choice == "5":
            if math.cos(radians) == 0:
                print(f"sec({angle}°) = undefined")
            else:
                result = 1 / math.cos(radians)
                print(f"sec({angle}°) = {result:.4f}")
        elif choice == "6":
            if math.tan(radians) == 0:
                print(f"cot({angle}°) = undefined")
            else:
                result = 1 / math.tan(radians)
                print(f"cot({angle}°) = {result:.4f}")
        else:
            print("Invalid choice. Please select a function from 1 to 6.")
            continue
        if not continue_prompt():
            print("Returning to main menu.")
            break

def power_root_calculator():
    print('\n--- Power and Root Calculator ---')
    print("1. Power")
    print("2. Square Root")
    print("3. Cube Root")
    print("4. nth Root")

    while True:
        choice = input("Select an operation (1-4): ").strip()
        if choice == "1":
            base = get_number("Enter the base: ")
            exponent = get_number("Enter the exponent: ")
            result = math.pow(base, exponent)
            print(f"{base}^{exponent} = {result:.4f}")
        elif choice == "2":
            num = get_number("Enter a number to find its square root: ", min_value=0)
            result = math.sqrt(num)
            print(f"Square root of {num} is {result:.4f}")
        elif choice == "3":
            num = get_number("Enter a number to find its cube root: ")
            result = math.copysign(abs(num) ** (1/3), num)
            print(f"Cube root of {num} is {result:.4f}")
        elif choice == "4":
            num = get_number("Enter a number to find its nth root: ")
            n = get_number("Enter the value of n (root degree): ", min_value=1, num_type=int)
            result = math.copysign(abs(num) ** (1/n), num)
            print(f"{n}th root of {num} is {result:.4f}")
        else:
            print("Invalid choice. Please select an operation from 1 to 4.")
            continue
        if not continue_prompt():
            print("Returning to main menu.")
            break

def statistics_calculator():
    print('\n--- Statistics Calculator ---')
    while True:
        data = []
        print("Enter numbers for statistical analysis (type 'done' to finish):")
        while True:
            entry = input().strip().lower()
            if entry == "done":
                break
            try:
                num = float(entry)
                data.append(num)
            except ValueError:
                print("Invalid input. Please enter a valid number or 'done' to finish.")
        
        if not data:
            print("No data entered. Returning to main menu.")
            return
        
        print(f"Data: {data}")
        print(f"Mean: {mean(data):.4f}")
        print(f"Median: {median(data):.4f}")
        modes = multimode(data)
        if len(modes) == 1:
            print(f"Mode: {modes[0]:.4f}")
        else:
            print(f"Modes: {modes}")
        if len(data) > 1:
            print(f"Standard Deviation: {stdev(data):.4f}")
        else:
            print("Standard Deviation: Not applicable for a single data point.")
        print(f"Sum: {sum(data):.4f}")
        print(f"Count: {len(data)}")
        print(f"Minimum: {min(data):.4f}")
        print(f"Maximum: {max(data):.4f}")
        
        if not continue_prompt("Calculate statistics for another dataset? (y/n): "):
            print("Returning to main menu.")
            break

def time_calculator():
    print('\n--- Time Calculator ---')
    print("1. Convert seconds to minutes")
    print("2. Convert seconds to hours")
    print("3. Convert seconds to days")
    print("4. Convert minutes to hours")
    print("5. Convert minutes to days")
    print("6. Convert hours to days")
    print("7. Add time (seconds + minutes + hours)")
    print("8. Subtract time (seconds - minutes - hours)")

    while True:
        choice = input("Select an operation (1-8): ").strip()
        if choice == "1":
            seconds = get_number("Enter seconds: ", min_value=0)
            minutes = seconds / 60
            print(f"{seconds} seconds = {minutes:.2f} minutes")
        elif choice == "2":
            seconds = get_number("Enter seconds: ", min_value=0)
            hours = seconds / 3600
            print(f"{seconds} seconds = {hours:.2f} hours")
        elif choice == "3":
            seconds = get_number("Enter seconds: ", min_value=0)
            days = seconds / 86400
            print(f"{seconds} seconds = {days:.2f} days")
        elif choice == "4":
            minutes = get_number("Enter minutes: ", min_value=0)
            hours = minutes / 60
            print(f"{minutes} minutes = {hours:.2f} hours")
        elif choice == "5":
            minutes = get_number("Enter minutes: ", min_value=0)
            days = minutes / 1440
            print(f"{minutes} minutes = {days:.2f} days")
        elif choice == "6":
            hours = get_number("Enter hours: ", min_value=0)
            days = hours / 24
            print(f"{hours} hours = {days:.2f} days")
        elif choice == "7":
            s1 = get_number("Enter first time in seconds: ", min_value=0)
            m1 = get_number("Enter first time in minutes: ", min_value=0)
            h1 = get_number("Enter first time in hours: ", min_value=0)
            s2 = get_number("Enter second time in seconds: ", min_value=0)
            m2 = get_number("Enter second time in minutes: ", min_value=0)
            h2 = get_number("Enter second time in hours: ", min_value=0)
            total_seconds = s1 + s2 + (m1 + m2) * 60 + (h1 + h2) * 3600
            print(f"Total time: {total_seconds} seconds")
        elif choice == "8":
            s1 = get_number("Enter time in seconds: ", min_value=0)
            m1 = get_number("Enter time to subtract in minutes: ", min_value=0)
            h1 = get_number("Enter time to subtract in hours: ", min_value=0)
            total_seconds = s1 - m1 * 60 - h1 * 3600
            if total_seconds < 0:
                print("Result is negative time.")
            else:
                print(f"Remaining time: {total_seconds} seconds")
        else:
            print("Invalid choice. Please select an operation from 1 to 8.")
            continue
        if not continue_prompt():
            print("Returning to main menu.")
            break

def matrix_calculator():
    print('\n--- Matrix Calculator ---')
    print("1. Add two matrices")
    print("2. Subtract two matrices")
    print("3. Multiply two matrices")
    print("4. Transpose a matrix")

    def get_matrix(prompt):
        rows = get_number(f"{prompt} - Enter number of rows: ", min_value=1, num_type=int)
        cols = get_number(f"{prompt} - Enter number of columns: ", min_value=1, num_type=int)
        matrix = []
        for i in range(rows):
            while True:
                try:
                    row_input = input(f"Row {i+1} (space separated): ").strip()
                    row = list(map(float, row_input.split()))
                    if len(row) != cols:
                        print(f"Row must have exactly {cols} elements.")
                        continue
                    matrix.append(row)
                    break
                except ValueError:
                    print("Invalid input. Please enter numbers separated by spaces.")
        return matrix

    def print_matrix(matrix):
        for row in matrix:
            print(" ".join(f"{x:.2f}" for x in row))

    while True:
        choice = input("Select an operation (1-4): ").strip()
        if choice == "1" or choice == "2":
            print("Matrix A:")
            A = get_matrix("Matrix A")
            print("Matrix B:")
            B = get_matrix("Matrix B")
            if len(A) != len(B) or len(A[0]) != len(B[0]):
                print("Matrices must have the same dimensions for this operation.")
                continue
            result = []
            for i in range(len(A)):
                row = []
                for j in range(len(A[0])):
                    if choice == "1":
                        row.append(A[i][j] + B[i][j])
                    elif choice == "2":
                        row.append(A[i][j] - B[i][j])
                result.append(row)
            print("Result:")
            print_matrix(result)
        elif choice == "3":
            print("Matrix A:")
            A = get_matrix("Matrix A")
            print("Matrix B:")
            B = get_matrix("Matrix B")
            if len(A[0]) != len(B):
                print("Number of columns in A must equal number of rows in B for multiplication.")
                continue
            result = [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
            print("Result:")
            print_matrix(result)
        elif choice == "4":
            print("Matrix:")
            A = get_matrix("Matrix")
            result = [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]
            print("Transpose:")
            print_matrix(result)
        else:
            print("Invalid choice. Please select an operation from 1 to 4.")
            continue
        if not continue_prompt():
            print("Returning to main menu.")
            break

def display_menu():
    clear()
    print("\n--- Main Menu ---")
    print("1. Parity Check")
    print("2. Prime Check")
    print("3. Factorial Calculator")
    print("4. Simple Calculator")
    print("5. Geometric Calculator")
    print("6. Trigonometric Calculator")
    print("7. Power and Root Calculator")
    print("8. Statistics Calculator")
    print("9. Time Calculator")
    print("10. Matrix Calculator")
    print("11. Exit")

def main():
    menu = {
        "1": parity_check,
        "2": prime_check,
        "3": factorial,
        "4": simple_calculator,
        "5": geometric_calculator,
        "6": trigonometric_calculator,
        "7": power_root_calculator,
        "8": statistics_calculator,
        "9": time_calculator,
        "10": matrix_calculator
    }
    try:
        while True:
            display_menu()
            choice = input("Select an option (1-11): ").strip()
            func = menu.get(choice)
            if func:
                func()
            elif choice == "11":
                print("Exiting the program. Goodbye!")
                break
            else:
                print("Invalid choice. Please select a number from 1 to 11.")
    except (KeyboardInterrupt, EOFError):
        print("\nProgram interrupted. Exiting gracefully.")
        sys.exit()

if __name__ == "__main__":
    main()
