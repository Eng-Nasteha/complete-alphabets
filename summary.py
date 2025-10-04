
IDS = [1,2,3,4,5,6,7,8,8,5,4,3,5,8,9,10]   # liis integer ah
sent_money_room = [ ]            # kaydinta ID-yada lacag loo diray

for my_ID in IDS:
    if my_ID in sent_money_room:
        print("We already sent money to person with ID", my_ID)
    else:
        print("We get money a person who ID", my_ID)
        sent_money_room.append(my_ID)   # ku dar ID-ga la diro


storedemail = "nalka@gmail.com"
storedphone = "612111"
storedpassword = "25"

email_or_phone = input("Enter email or phone: ")

if email_or_phone == storedemail or email_or_phone == storedphone:
    pass
elif email_or_phone != storedemail and email_or_phone != storedphone:
         print("Your email or phone is incorrect")

         password = input("Enter password: ")
         if password == storedpassword:
             print("Welcome!")
         else:
             print("Invalid password")
             #pass
 Email and phone

stored_Email = ("nasteha@gmail.com")
stored_phone = ("252612242538")
#check Email
print("Enter your Email")
for number_of_attempt in range(3):
    user_Email = input()
    if user_Email == stored_Email:
        print("your Email correct")
        break
    else:      
      
        print("incorrect Email ,No more attempts")
#check phone        
print("Enter your phone")

for number_of_attempt in range(3):
    user_phone = input()
    if user_phone == stored_phone:
        print("your phone is correct")
    else:      
      
        print("incorrect phone ,sorry No more attempts")
# complete Alphabets

letter = input("Geli xaraf: ")

if letter.isalpha() and len(letter) == 1:   # hubi inuu xaraf keliya yahay
    letter = letter.lower()  # hadduu yar yahay wuxuu u beddelaa yer yer
    letter = letter.upper()     # hadduu waa weyn yahay wuxuu u beddelaa waa weyn
    if letter == "Z":
        print("xarafkii u dambeyey la gaarey Z")
    else:
        code = ord(letter)     #chr = -->number-->letter  #ord = -->number-->letter
        while code <= ord("Z"):
            print(chr(code))
            code += 1
        
else:
    print("Fadlan geli xaraf A-Z dhexdiisa ah")

 #while loop
counter = 0
stop = 9
while counter<=stop:
    counter +=1
    print(str(counter) + ".Hello world")

start =1
End =10
while start <=End:
    print(start)
    start +=1
start =10
End =1
while start >=End:
    print(start)
    start -=1

start = 30
End = 60
while start <= End:
    if start ==32 or start ==42:
         start +=1
         continue
    print(start)
    start +=1 

# random-->tira idil wax kastey noqon kartaa balse waa in ay isku xigin dhaammaan number

import random
user_random=random.randint(2,20)
print(user_random)
pass


#guess game

import random
displayed_No= ""    #i will display No to the variable
counter=1
for No  in range (1,40):
    my_random_No = random.randint(1,10)     #this variable store new random
    if str(my_random_No) in displayed_No:     #check the No before displayed
       # skip
       continue
    else:
        if counter ==11:     #check counter before you can print
            break
        print(my_random_No)   #stored printed No after you display
        displayed_No += str(my_random_No)
        counter ==11                #increment
        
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
        
                
    
    

