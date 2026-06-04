def calculate(a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        return a / b
    else:
        return "Invalid Operator"


try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    op = input("Enter operation (+, -, *, /): ")

    result = calculate(a, b, op)

    print(f"Result: {result}")

except ValueError:
    print("Error: Please enter valid numbers")

except ZeroDivisionError:
    print("Error: Division by zero is not allowed")