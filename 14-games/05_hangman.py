# 05_hangman.py
# Topic: Games - hangman with a fixed word and guesses
# This program plays hangman with a fixed word and a fixed list
# of guesses (seeded demo, same every run): each wrong guess
# costs a life, each right guess reveals the letter.

word = "python"  # change this value to try your own input
guesses = ["p", "x", "y", "t", "h", "o", "n"]  # change these values to try your own input
lives = 6

revealed = ["_"] * len(word)
print("Word:", " ".join(revealed), f"({len(word)} letters, {lives} lives)")

for guess in guesses:
    if guess in word:
        for i, letter in enumerate(word):
            if letter == guess:
                revealed[i] = guess
        print(f"Guess {guess!r}: correct! ->", " ".join(revealed))
    else:
        lives -= 1
        print(f"Guess {guess!r}: wrong! Lives left: {lives}")

    if "_" not in revealed:
        print(f"You win! The word was {word!r}.")
        break
else:
    print(f"Game over! The word was {word!r}.")

# Sample run:
#   $ python3 05_hangman.py
#   Output:
#   Word: _ _ _ _ _ _ (6 letters, 6 lives)
#   Guess 'p': correct! -> p _ _ _ _ _
#   Guess 'x': wrong! Lives left: 5
#   Guess 'y': correct! -> p y _ _ _ _
#   Guess 't': correct! -> p y t _ _ _
#   Guess 'h': correct! -> p y t h _ _
#   Guess 'o': correct! -> p y t h o _
#   Guess 'n': correct! -> p y t h o n
#   You win! The word was 'python'.
