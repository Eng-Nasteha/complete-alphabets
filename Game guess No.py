#Game for the guess number


import random
the_hidden_No= random.randint(1,20)    #variable stored hidden No
#used friendly message
print("Hi player,this is guess game.welcome.")
print(" He will see if you are a good guesser")
print("=============")
for counter in range(8):
    player_guessed_No =int(input("guess the hidden number"))  #ask the player hidden No
    if the_hidden_No == player_guessed_No :
        print("Heeeey!! you hid the nails! you are a good guesser")
        break
    elif player_guessed_No > the_hidden_No:
        print("you are Exceed.")
    elif player_guessed_No <the_hidden_No:
        print("you are less No.")
    
    if counter ==7:
        print("Nooooo! you are over")
        print("the hidden No was" + str())
        
        
        
        
    
