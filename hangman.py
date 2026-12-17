
import random

# Words for the player to guess
words = ["python", "apple", "tiger", "school", "computer"]

# Pick a random word
word = random.choice(words)

guessed_letters = []
remaining_attempts = 6

print("Welcome to Hangman Game!")
print("Try to guess the hidden word, one letter at a time.")

while remaining_attempts > 0:

    # Show the letters guessed so far
    hidden_word = ""

    for letter in word:
        if letter in guessed_letters:
            hidden_word += letter + " "
        else:
            hidden_word += "_ "

    print("\nWord:", hidden_word)
    print("Attempts left:", remaining_attempts)

    # Check if the player guessed the whole word
    if all(letter in guessed_letters for letter in word):
        print("\nCongratulations! You guessed the word!")
        break

    guess = input("Enter a letter: ").lower()

    # Make sure the input is valid
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    # Avoid guessing the same letter again
    if guess in guessed_letters:
        print("You have already guessed that letter!")
        continue

    guessed_letters.append(guess)

    # Check the player's guess
    if guess in word:
        print("Nice! That letter is in the word.")
    else:
        print("Oops! That letter is not in the word.")
        remaining_attempts -= 1

# Display the final result
if all(letter in guessed_letters for letter in word):
    print("\nYou won! Great job!")
else:
    print("\nGame Over! Better luck next time.")
    print("The word was:", word)
