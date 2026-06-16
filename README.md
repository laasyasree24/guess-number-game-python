# Guess The Number Game

## Project Overview

Guess The Number Game is a command-line based Python game where the computer generates a random secret number, and the player has to guess it correctly. The game provides hints after every guess and tracks the total number of attempts taken by the player.

This project was built as part of a Python Development Internship project.

---

## Features Implemented

* Generate a random secret number using Python's random module
* Difficulty Levels

  * Easy → Number between 1 and 50
  * Medium → Number between 1 and 100
  * Hard → Number between 1 and 200
* User enters guesses continuously until correct
* Higher / Lower hints after every incorrect guess
* Input validation for invalid entries
* Range validation based on selected difficulty
* Attempt counter to track total guesses
* Play Again option to restart the game after completion
* User-friendly command line interface

---

## Technologies Used

* Python
* random module
* Loops
* Conditional Statements
* Exception Handling (try-except)

---

## How the Program Works

1. User selects a difficulty level
2. Program generates a random secret number within that range
3. User enters a guess
4. Program checks the guess and gives hints

   * Too low → Guess higher
   * Too high → Guess lower
5. Attempts are counted for each valid guess
6. When the correct number is guessed, the total attempts are displayed
7. User can choose to play again or exit

---

## Sample Output

Choose Difficulty

1. Easy
2. Medium
3. Hard

Enter choice: 2

I am thinking of a number between 1 and 100

Enter your guess: 50
Too low! Try a higher number.

Enter your guess: 75
Congratulations! You've guessed the number 75!

You took 2 attempts.

Do you want to play again? (y/n)

---

## Learning Outcomes

Through this project, I practiced:

* Random number generation
* Loop handling
* Conditional logic
* Input validation
* Exception handling
* Building interactive command-line applications
* Structuring game logic in Python

---

## Future Improvements

* Scoreboard system
* Best score tracking
* Timer-based challenge mode
* Limited attempts mode
* Graphical User Interface (GUI) version

---

## Author

A.Laasya Sree
Python Development Internship Project
