def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


while True:
    print("\n--- SIMPLE CALCULATOR ---")
    print("1. Calculate")
    print("2. Clear")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        try:
            num1 = float(input("Enter first number: "))

            operator = input("Enter operator (+, -, *, /): ")

            if operator not in ["+", "-", "*", "/"]:
                print("Invalid operator")
                continue

            num2 = float(input("Enter second number: "))

            if operator == "+":
                result = add(num1, num2)
                print("Result:", result)

            elif operator == "-":
                result = subtract(num1, num2)
                print("Result:", result)

            elif operator == "*":
                result = multiply(num1, num2)
                print("Result:", result)

            elif operator == "/":
                if num2 == 0:
                    print("Error: Cannot divide by zero")
                else:
                    result = divide(num1, num2)
                    print("Result:", result)

        except ValueError:
            print("Invalid input! Please enter numbers only.")

    elif choice == "2":
        print("Calculator cleared.")

    elif choice == "3":
        print("Thank you for using the calculator!")
        break

    else:
        print("Invalid choice! Please select 1, 2, or 3.")