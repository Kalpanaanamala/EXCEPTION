try:
    correct_pin = 1234
    attempts = 3
    while attempts>0:
        pin = int(input("Enter PIN: "))
        if pin == correct_pin:
            print("Access Granted")
            break
        else:
            attempts -= 1
            print("Wrong PIN. Attempts left:", attempts)
        if attempts == 0:
            raise Exception("card blocked")
except ValueError:
    print("Invalid PIN format")
except Exception as e:
    print("Error:", e)