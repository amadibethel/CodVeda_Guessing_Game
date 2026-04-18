import random


def play_game():
    print("Welcome to the Number Guessing Game!")
    print("I have selected a number between 1 and 100.")
    print("Try to guess it!\n")

    secret_number = random.randint(1, 100)
    max_attempts = 7
    attempts = 0

    while attempts < max_attempts:
        try:
            guess = int(input(f"Attempt {attempts + 1}/{max_attempts} - Enter your guess: "))
        except ValueError:
            print("Invalid input. Please enter a valid number.\n")
            continue

        # Check range
        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100.\n")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low!\n")

        elif guess > secret_number:
            print("Too high!\n")

        else:
            print(f"Congratulations! You guessed the number {secret_number} in {attempts} attempts!")
            return

    print(f"Game Over! You've used all {max_attempts} attempts.")
    print(f"The correct number was: {secret_number}")


if __name__ == "__main__":
    play_game()
