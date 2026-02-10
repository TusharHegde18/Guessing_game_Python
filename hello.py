import random

def play_game():
    print("=" * 50)
    print("🎮 WELCOME TO THE NUMBER GUESSING GAME! 🎮")
    print("=" * 50)
    print("\nI'm thinking of a number between 1 and 100.")
    print("Can you guess what it is?\n")

    # Generate random number
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10

    while attempts < max_attempts:
        attempts_left = max_attempts - attempts
        print(f"Attempts remaining: {attempts_left}")

        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < 1 or guess > 100:
                print("⚠️  Please guess a number between 1 and 100!\n")
                attempts -= 1  # Don't count invalid guesses
                continue

            if guess < secret_number:
                print("📈 Too low! Try a higher number.\n")
            elif guess > secret_number:
                print("📉 Too high! Try a lower number.\n")
            else:
                print("\n" + "=" * 50)
                print(f"🎉 CONGRATULATIONS! You won! 🎉")
                print(f"The number was {secret_number}")
                print(f"You guessed it in {attempts} attempts!")
                print("=" * 50)
                return

        except ValueError:
            print("⚠️  Please enter a valid number!\n")
            attempts -= 1  # Don't count invalid inputs

    print("\n" + "=" * 50)
    print(f"😢 Game Over! You've run out of attempts.")
    print(f"The secret number was {secret_number}")
    print("=" * 50)

def main():
    while True:
        play_game()

        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again not in ['yes', 'y']:
            print("\nThanks for playing! Goodbye! 👋")
            break
        print("\n")

if __name__ == "__main__":
    main()
