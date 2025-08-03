# Basic Python Calculator

# Ask for the first number
num1 = float(input("Enter the first number: "))

# Ask for the second number
num2 = float(input("Enter the second number: "))

# Ask for the operation (+, -, *, /)
operation = input("Choose an operation (+, -, *, /): ")

# Perform the calculation
if operation == "+":
    print(f"{num1} + {num2} = {num1 + num2}")

elif operation == "-":
    print(f"{num1} - {num2} = {num1 - num2}")

elif operation == "*":
    print(f"{num1} * {num2} = {num1 * num2}")

elif operation == "/":
    if num2 != 0:
        print(f"{num1} / {num2} = {num1 / num2}")
    else:
        print("You can't divide by zero!")

else:
    print("Invalid operation. Please choose +, -, *, or /.")
