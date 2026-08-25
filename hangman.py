import random

words = ["python", "computer", "program", "coding", "software"]

word = random.choice(words)
display = ["_"] * len(word)
wrong = 0

print("Welcome to Hangman!")

while wrong < 6 and "_" in display:

    print("\nWord:", " ".join(display))
    print("Wrong guesses:", wrong)

    guess = input("Guess a letter: ").lower()

    if guess in word:
        print("Correct!")

        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess

    else:
        wrong += 1
        print("Wrong guess!")

if "_" not in display:
    print("\nCongratulations! You won!")
    print("The word was:", word)
else:
    print("\nGame Over!")
    print("The word was:", word)
