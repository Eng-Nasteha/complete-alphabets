# break= get out of the loop
#continue= stip

#example(one)
for number in range (10000000):
    #ask the uiser input
    my_input=input("Enter any number or lettter your want Except:stop")
    if my_input.lower() == "stop".lower():
        print(".......")
    
        print ("I am out of the loop")
        break
example (two)
username= input ("please enter the name" )
Alphapets = "abcdefghigklmnopqrstuvwxyz"
for letter in username: #['d','h','e','e','h','o']
    if letter not in Alphapets:
       print("sorry you are not the user")
       break
       print(letter)
       continue
#example (three)
for N in range(1,50):
    if N==7 or N==10:
     continue
    else:
        print(N)
        
    
       
   #exampe (four)
IDs="1234567893728"
sent_room_money = ''
for myID in IDs:
    if myID in sent_room_money:
        print("we alredy money to this id",myID)
        continue
    print("sent money a person whose id",myID)
    sent_room_money += myID
        
    

    
