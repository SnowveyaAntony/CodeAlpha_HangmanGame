# CodeAlpha Internship - Task 1
# Hangman Game

import random


def choose_word():
    words = [
        "python",
        "computer",
        "programming",
        "internet",
        "security"
    ]

    return random.choice(words)


def display_word(word, guessed_letters):
    result = ""

    for letter in word:
        if letter in guessed_letters:
            result += letter + " "
        else:
            result += "_ "

    return result


def play_game():
    word = choose_word()
    guessed_letters = []
    incorrect_guesses = 0
    max_incorrect_guesses = 6

    print("=" * 50)
    print("             CODEALPHA HANGMAN")
    print("=" * 50)
    print("Guess the word one letter at a time.")
    print(f"You have {max_incorrect_guesses} incorrect guesses.")

    while incorrect_guesses < max_incorrect_guesses:

        print("\nWord:", display_word(word, guessed_letters))

        if all(letter in guessed_letters for letter in word):
            print("\nCongratulations! You guessed the word!")
            print("The word was:", word)
            return

        guess = input("Enter a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Correct guess!")

        else:
            incorrect_guesses += 1
            remaining = max_incorrect_guesses - incorrect_guesses

            print("Incorrect guess!")
            print(f"Incorrect guesses remaining: {remaining}")

    print("\nGame Over!")
    print("The word was:", word)


def main():
    while True:
        play_game()

        choice = input(
            "\nDo you want to play again? (y/n): "
        ).lower().strip()

        if choice != "y":
            print("\nThank you for playing Hangman!")
            break


if __name__ == "__main__":
    main()