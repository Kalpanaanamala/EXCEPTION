secret_number = 2223
guess = 0
while guess != secret_number:
    guess = int(input("Enter your guess: "))
    if guess == secret_number:
        print("Correct your guessed the number.")
    else:
        print("Wrong guess. Try again!")