import sys
import math
from statistics import mean, median, mode, stdev, StatisticsError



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
        for i in range(2, int(math.sqrt(num)) + 1):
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

        if input("Calculate another factorial? (y/n): ").lower().strip() != "y":
            print("Returning to main menu.")
            break
    
def simple_calculator():
    print('\n--- Simple Calculator ---')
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
    while True:
        num1 = get_number("Enter the first number: ")
        num2 = get_number("Enter the second number: ")
        operation = input("Enter the operation (+, -, *, /): ").strip()
        if operation == "+":
            result = add(num1, num2)
        elif operation == "-":
            result = subtract(num1, num2)
        elif operation == "*":
            result = multiply(num1, num2)
        elif operation == "/":
            result = divide(num1, num2)
        else:
            print("Invalid operation.")
            continue
        print(f"Result: {result}")
        if input("Calculate another operation? (y/n): ").lower().strip() != "y":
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
        if input("Calculate another shape? (y/n): ").lower().strip() != "y":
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
        if input("Calculate another function? (y/n): ").lower().strip() != "y":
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
        if input("Calculate another operation? (y/n): ").lower().strip() != "y":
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
        try:
            print(f"Mode: {mode(data):.4f}")
        except StatisticsError:
            print("Mode: No unique mode found.")
        if len(data) > 1:
            print(f"Standard Deviation: {stdev(data):.4f}")
        else:
            print("Standard Deviation: Not applicable for a single data point.")
        print(f"Sum: {sum(data):.4f}")
        print(f"Count: {len(data)}")
        print(f"Minimum: {min(data):.4f}")
        print(f"Maximum: {max(data):.4f}")
        
        if input("Calculate statistics for another dataset? (y/n): ").lower().strip() != "y":
            print("Returning to main menu.")
            break

def display_menu():
    print("\n--- Main Menu ---")
    print("1. Parity Check")
    print("2. Prime Check")
    print("3. Factorial Calculator")
    print("4. Simple Calculator")
    print("5. Geometric Calculator")
    print("6. Trigonometric Calculator")
    print("7. Power and Root Calculator")
    print("8. Statistics Calculator")
    print("9. Exit")

def main():
    try:
        while True:
            display_menu()
            choice = input("Select an option (1-9): ").strip()
            if choice == "1":
                parity_check()
            elif choice == "2":
                prime_check()
            elif choice == "3":
                factorial()
            elif choice == "4":
                simple_calculator()
            elif choice == "5":
                geometric_calculator()
            elif choice == "6":
                trigonometric_calculator()
            elif choice == "7":
                power_root_calculator()
            elif choice == "8":
                statistics_calculator()
            elif choice == "9":
                print("Exiting the program. Goodbye!")
                break
            else:
                print("Invalid choice. Please select a number from 1 to 9.")
    except (KeyboardInterrupt, EOFError):
        print("\nProgram interrupted. Exiting gracefully.")
        sys.exit()

if __name__ == "__main__":
    main()
