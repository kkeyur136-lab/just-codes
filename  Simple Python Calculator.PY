# Simple Python Calculator

print("===== Python Calculator =====")

while True:
    print("\nChoose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus (%)")
    print("6. Power (^)")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == "7":
        print("Calculator Closed. Goodbye!")
        break

    if choice in ["1", "2", "3", "4", "5", "6"]:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == "1":
                print(f"\nResult: {num1} + {num2} = {num1 + num2}")

            elif choice == "2":
                print(f"\nResult: {num1} - {num2} = {num1 - num2}")

            elif choice == "3":
                print(f"\nResult: {num1} * {num2} = {num1 * num2}")

            elif choice == "4":
                if num2 == 0:
                    print("Error: Division by zero is not allowed.")
                else:
                    print(f"\nResult: {num1} / {num2} = {num1 / num2}")

            elif choice == "5":
                if num2 == 0:
                    print("Error: Modulus by zero is not allowed.")
                else:
                    print(f"\nResult: {num1} % {num2} = {num1 % num2}")

            elif choice == "6":
                print(f"\nResult: {num1} ^ {num2} = {num1 ** num2}")

        except ValueError:
            print("Invalid input! Please enter numeric values.")

    else:
        print("Invalid choice! Please select between 1 and 7.")