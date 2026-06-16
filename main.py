import random

while True:   # Main game loop

    # Difficulty selection loop
    while True:
        print("=================================")
        print("      GUESS THE NUMBER GAME")
        print("=================================")
        print("Choose Difficulty")
        print("1. Easy")
        print("2. Medium")
        print("3. Hard")

        choice = input("Enter choice: ")

        if choice == "1":
            max_number = 50
            break

        elif choice == "2":
            max_number = 100
            break

        elif choice == "3":
            max_number = 200
            break

        else:
            print("Invalid choice. Please try again.")
            continue

    # Start game after valid difficulty
    secret_number = random.randint(1, max_number)
    attempts = 0

    print("=================================")
    print(f"I am thinking of a number between 1 and {max_number}")

    # Guessing loop
    while True:
        try:
            guess = int(input("Enter your guess: "))

            if guess < 1 or guess > max_number:
                print(f"Please enter a number between 1 and {max_number}.")
                continue

            attempts += 1

            if guess < secret_number:
                print("Too low! Try a higher number.")

            elif guess > secret_number:
                print("Too high! Try a lower number.")

            else:
                print(f"Congratulations! You've guessed the number {secret_number}!")
                if attempts <= 3:
                    print("Excellent guessing! 🌟")

                elif attempts <= 7:
                    print("Good job! 👍")

                else:
                    print("You got it, but took many attempts 😄")
                    break

        except ValueError:
            print(f"Invalid input. Please enter a number between 1 and {max_number}.")
            continue

    # Play again
    play_again = input("Do you want to play again? (y/n): ").lower()

    if play_again == 'y':
        print("Starting a new game...")
        continue

    else:
        print("\nThanks for playing!")
        print("Goodbye 👋")
        break