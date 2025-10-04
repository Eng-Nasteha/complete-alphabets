#Game for the guess letter


import random
import string

the_hidden_letter = random.choice(string.ascii_uppercase)     # variable stored hidden letter

# friendly message
print("Hi player, this is guess game. Welcome!")
print("We will see if you are a good guesser.")
print("=============")

for counter in range(3):  # 3 chances
    player_guessed_letter = input("Guess the hidden letter: ").upper()  # ask player
    
    if the_hidden_letter == player_guessed_letter:
        print("Heeeey!! You got it! You are a good guesser ")
        break
    elif player_guessed_letter > the_hidden_letter:
        print("Too high in alphabet order .")
    elif player_guessed_letter < the_hidden_letter:
        print("Too low in alphabet order .")
    
    if counter == 2:  # last chance
        print("Nooooo! You are out of tries ")
        print("The hidden letter was " + the_hidden_letter)
