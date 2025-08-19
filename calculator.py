num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operation = input("Enter operation (+, -, *, /): ")

if operation == "+":
    AdditionU_result = num1 + num2
elif operation == "-":
    Subtraction_result = num1 - num2
elif operation == "*":
    Multiplication_result = num1 * num2
elif operation == "/":
    Division_result = num1 / num2
else:
    result = "Invalid operation"

print("Result:", AdditionU_result if operation == "+" else
      Subtraction_result if operation == "-" else
      Multiplication_result if operation == "*" else
      Division_result if operation == "/" else
      "Invalid operation")