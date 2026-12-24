# Multiple Calculations Using For Loop

for calculation in range(3):

    print("\nCalculation", calculation + 1)

    num1 = float(input("Enter first value: "))
    num2 = float(input("Enter second value: "))
    operator = input("Choose operator (+, -, *, /): ")

    if operator == "+":
        print("Result:", num1 + num2)
    elif operator == "-":
        print("Result:", num1 - num2)
    elif operator == "*":
        print("Result:", num1 * num2)
    elif operator == "/":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Error: Cannot divide by zero")
    else:
        print("Invalid operator")
