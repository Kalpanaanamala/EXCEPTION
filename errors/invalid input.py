try:
    num = int(input("Enter a number:"))
    print("You entered:", num)
except ValueError:
    print("Invalid input! please enter a number:")