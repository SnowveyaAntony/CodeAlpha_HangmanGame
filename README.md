# CodeAlpha Internship - Task 1

## Hangman Game

### Project Description

This project is a simple Hangman Game developed in Python as part of the CodeAlpha Internship - Task 1.

The player has to guess a randomly selected word by entering one letter at a time. The player gets a maximum of 6 incorrect guesses before the game ends.

### Objectives

* Learn Python functions and loops.
* Practice conditional statements.
* Use lists and strings.
* Generate random words using Python's `random` module.
* Handle user input and validation.
* Build a simple interactive console-based game.

### Technologies Used

* Python 3
* Random module
* Command Line / Terminal

### How the Game Works

1. The program randomly selects a word from a predefined list.
2. The word is initially displayed using underscores.
3. The player enters one letter at a time.
4. If the letter is present in the word, it is revealed.
5. If the letter is incorrect, the incorrect guess count increases.
6. The player has a maximum of 6 incorrect guesses.
7. The player wins by guessing all letters before reaching the limit.
8. After the game ends, the player can choose whether to play again.

### Project Structure

```text
CodeAlpha_Hangman/
│
├── hangman.py
└── README.md
```

### How to Run

Make sure Python is installed on your computer.

Open the terminal in the project folder and run:

```bash
python hangman.py
```

### Example

```text
==================================================
             CODEALPHA HANGMAN
==================================================
Guess the word one letter at a time.
You have 6 incorrect guesses.

Word: _ _ _ _ _ _

Enter a letter: p
Correct guess!

Word: p _ _ _ _ _
```

### Features

* Random word selection
* Letter-by-letter guessing
* Input validation
* Duplicate guess detection
* Six incorrect guesses allowed
* Replay option
* Simple console-based interface

### Concepts Used

* Functions
* Lists
* Strings
* If-else statements
* While loops
* For loops
* `random.choice()`
* User input
* Boolean conditions

### Internship Details

**Program:** CodeAlpha Internship
**Task:** Task 1 - Hangman Game
**Language:** Python

### License

This project was created for educational and internship purposes.
