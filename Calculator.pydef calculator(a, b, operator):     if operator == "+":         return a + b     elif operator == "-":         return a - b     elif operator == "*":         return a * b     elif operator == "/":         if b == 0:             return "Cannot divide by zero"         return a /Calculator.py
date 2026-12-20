def calculator(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0:
            return "Cannot divide by zero"
        return a / b
    else:
        return "Invalid operator"


a = float(input("First number: "))
b = float(input("Second number: "))
operator = input("Operator (+,-,*,/): ")

print("Result:", calculator(a, b, operator))
