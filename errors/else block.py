try:
    num = int(input("Enter a number:"))
    print(10/num)
except ZeroDivisionError:
    print("cannot divide by zero")
except ValueError:
    print("Invalid input")
else:
    print("No error occupied")