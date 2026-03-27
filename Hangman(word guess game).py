import random

# List of words
words = ["python", "computer", "science", "programming", "hangman"]

# Choose a random word
word = random.choice(words)

guessed_letters = []
tries = 6

print(" Welcome to Hangman Game!")

while tries > 0:
    display_word = ""

    # Show guessed letters and blanks
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word.strip())
    print("Tries left:", tries)

    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print(" Enter a single valid letter.")
        continue

    if guess in guessed_letters:
        print(" You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check guess
    if guess in word:
        print(" Correct guess!")
    else:
        print(" Wrong guess!")
        tries -= 1

    # Check win condition
    if all(letter in guessed_letters for letter in word):
        print("\n Congratulations! You guessed the word:", word)
        break

# If out of tries
if tries == 0:
    print("\n Game Over! The word was:", word)
