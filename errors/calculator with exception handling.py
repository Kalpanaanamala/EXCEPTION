try:
    a = int(input("Enter first number:"))
    b = int(input("Enter second number:"))
    print("Choose operation: +, -, *, /")
    op = input("Enter operator: ")

    if op == "+":
        print("Result:", a+b)
    elif op == "-":
        print("Result:", a-b)
    elif op == "*":
        print("Result:", a*b)
    elif op == "/":
        print("Result:", a/b)
    else:
        print("Invalid operator")
except ZeroDivisionError:
    print("Error: cannot didive by zero")
except ValueError:
    print("Invalid input")
else:
    print("Clculation successful")
