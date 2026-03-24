try:
    num = int(input("Enter a number"))
    print("You entered:", num)
except ValueError:
    print("Error: Invalid input. please enter a number")