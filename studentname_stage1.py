# Stage 1: Basic Calculator

def calculator(num1, num2, operator):
    # result
    result = None
    error = None
    # to perform calculation
    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        if num2 == 0:
            error = "Error: Division by zero is not allowed."
        else:
            result = num1 / num2
    else:
        error = "Invalid operator. Please use +, -, *, or /."
    return result, error


# Take input from user
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /): ")

# calculate
result, error = calculator(num1, num2, operator)

if (result is not None):
    print("Result =", result)
else:
    print(error)
