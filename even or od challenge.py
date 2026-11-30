import random

print("=== Even or Odd Number Game ===")

while True:
    number = random.randint(1, 100)
    guess = input("Guess whether the number is Even or Odd (E/O): ").lower()

    print("The number is:", number)

    if number % 2 == 0:
        result = "even"
    else:
        result = "odd"

    if guess == result[0]:
        print("Correct! You guessed it right!")
    else:
        print("Wrong guess!")

    play_again = input("Do you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("Thanks for playing!")
        break
