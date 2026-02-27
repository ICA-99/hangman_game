import random
from termcolor import colored

# Hangman ASCII stages
stages = [
    '''
     ------
     |    |
          |
          |
          |
          |
    --------
    ''',
    '''
     ------
     |    |
     O    |
          |
          |
          |
    --------
    ''',
    '''
     ------
     |    |
     O    |
     |    |
          |
          |
    --------
    ''',
    '''
     ------
     |    |
     O    |
    /|    |
          |
          |
    --------
    ''',
    '''
     ------
     |    |
     O    |
    /|\\   |
          |
          |
    --------
    ''',
    '''
     ------
     |    |
     O    |
    /|\\   |
    /     |
          |
    --------
    ''',
    '''
     ------
     |    |
     O    |
    /|\\   |
    / \\   |
          |
    --------
    '''
]

# Choose word
words = ["darjeeling", "python", "machine", "learning", "intelligence", "artificial", "computer"]
word = random.choice(words)

guessed_letters = []
attempts = 6

# Welcome banner
print(colored(
    "\n< - - - - - - - - - Welcome to Hangman Game - - - - - - - - - >",
    "cyan",
    attrs=["bold"]
))

# Game loop
while attempts > 0:

    # Show Hangman
    print(stages[6 - attempts])

    # Show words
    display = ""
    for ch in word:
        if ch in guessed_letters:
            display += ch + " "
        else:
            display += "_ "

    print(colored(f"Attempts left: {attempts}", "yellow"))
    print(colored(f"Word is: {display}", "blue"))
    
    # Win check
    if '_' not in display:
        print(colored("You won!\n", "green", attrs=["bold"]))
        break
    
    # Input
    guess = input(colored("\nGuess letter or word: ", "cyan")).lower()

    # Check, input is alphabet or not
    if not guess.isalpha():
        print(colored("Only alphabets are allowed!", "magenta"))
        continue
    
    # This part will be executed if input is a word, not a single letter
    if len(guess) > 1:
        if guess == word:
            print(colored("Correct! You won!\n", "green", attrs=["bold"]))
            break
        else:
            print(colored("Wrong word!", "red"))
            attempts -= 1

    # This part will be executed if input is a single letter, not a word
    else:
        if guess in guessed_letters:
            print(colored("Already guessed!", "yellow"))

        elif guess in word:
            guessed_letters.append(guess)
            print(colored("Correct letter!", "green"))

        else:
            print(colored("Wrong letter!", "red"))
            attempts -= 1
    
# Lose case
if attempts == 0:
    print(stages[-1])
    print(colored("You lost!", "white", "on_red", attrs=["bold"]))
    print(colored(f"The word was: {word}", "cyan"))
