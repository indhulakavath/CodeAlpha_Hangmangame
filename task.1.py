import random

words = ["python", "apple", "train", "house", "plant"]
word = random.choice(words)

guessed_letters = []

display = ["_"] * len(word)

incorrect_guesses = 0
max_incorrect = 6

print("Welcome to Hangman Game!")
print("You have 6 incorrect guesses allowed.")

while incorrect_guesses < max_incorrect and "_" in display:
    print("nWord:", " ".join(display))
    guess = input("Enter a letter: ").lower()

    
    if guess in guessed_letters:
        print("You already guessed that letter.")
    else:
        guessed_letters.append(guess)

        if guess in word:
            print("Correct guess!")
            
            for i in range(len(word)):
                if word[i] == guess:
                    display[i] = guess
        else:
            incorrect_guesses += 1
            print("Wrong guess!")
            print("Incorrect guesses left:", max_incorrect - incorrect_guesses)


if "_" not in display:
    print("nCongratulations! You guessed the word:", word)
else:
    print("nGame Over! The correct word was:", word)
