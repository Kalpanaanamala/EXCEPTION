age=int(input("Enter your age: "))
citizen=("Are you a citizen?(yes/no):")
if age >=18:
    if citizen=="yes":
        print("you are eligible to vote")
    else:
        print("you must to be citizen to vote")
else:
    print("you are not eligible to vote")