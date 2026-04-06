import random

word = random.choice(["apple", "tiger", "robot"])
guessed = ["_"] * len(word)
tries = 5

while tries > 0 and "_" in guessed:
    print(" ".join(guessed))
    letter = input("Guess a letter: ").lower()

    if letter in word:
        for i in range(len(word)):
            if word[i] == letter:
                guessed[i] = letter
    else:
        tries -= 1
        print("Wrong! Tries left:", tries)

if "_" not in guessed:
    print("You win! Word was:", word)
else:
    print("You lose! Word was:", word)