password = int(input("Enter a password:"))
if len(password)<6:
    raise Exception("password must be at least 6 characters")
print("Accepted")
