def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b

def main():
    print("Welcome to the simple calculator!")
    num1 = get_number("Enter the first number: ")
    num2 = get_number("Enter the second number: ")
    print("Select the operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    choice = input("Enter your choice (1/2/3/4): ")

    while True:
        if choice == "1":
            result = addition(num1, num2)
            print(f"The result of {num1} + {num2} is: {result}")
            break
        elif choice == "2":
            result = subtraction(num1, num2)
            print(f"The result of {num1} - {num2} is: {result}")
            break
        elif choice == "3":
            result = multiplication(num1, num2)
            print(f"The result of {num1} * {num2} is: {result}")
            break
        elif choice == "4":            
            result = division(num1, num2)
            print(f"The result of {num1} / {num2} is: {result}")
            break
        else:
            print("Invalid choice. Please select a valid operation.")
            choice = input("Enter your choice (1/2/3/4): ")
         

    continue_calculation = input("Do you want to perform another calculation? (yes/no): ")
    if continue_calculation.lower() == "yes":
        main()
    else:
        print("Thank you for using the calculator. Goodbye!")   



if __name__ == "__main__":
    main()