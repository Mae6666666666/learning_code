from random import randint

random_number = randint(1, 100)
def guessing_number():
    attempts = 10
    while True:
        guess = int(input("guess a number between 1 and 100: "))
        if guess == random_number:
            print("You guessed right!")
            break
        else:
            attempts -= 1
            print(f"Wrong! you have {attempts} attempts left")
            if guess > random_number:
                print("Too high")
            else:
                print("Too low")
            if attempts == 0:
                print("You lose!")
                print(f"The number was {random_number}")
                break

guessing_number()
