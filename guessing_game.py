import random
def guess_game():
    lucky_num = random.randint(1, 100)
    while True:
        user_num = int(input("Enter your guess (1-100): "))
        if user_num == lucky_num:
            print("Congratulations! You guessed the number.")
            break
        elif user_num < lucky_num:
            print("Too low! Try again.")
        else:
            print("Too high! Try again.")
print("Thanks for playing the guessing game!")

guess_game()