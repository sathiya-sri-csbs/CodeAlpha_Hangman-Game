import random

# List of predefined words
words = ["apple", "tiger", "house", "river", "music"]

# Select a random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Number of incorrect guesses allowed
attempts = 6

print("Welcome to Hangman!")

while attempts > 0:
    display_word = ""

    # Display guessed letters and underscores
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check if the word is guessed
    if "_" not in display_word:
        print("Congratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check correct or incorrect guess
    if guess in word:
        print("Correct!")
    else:
        attempts -= 1
        print("Wrong! Attempts left:", attempts)

# If attempts become 0
if attempts == 0:
    print("Game Over! The word was:", word)