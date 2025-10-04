##IDS=[1,2,3,4,5,6,7,8,9,10]
##sent_money_room=[]
##for my_ID  in IDS:
##    print("we get money a person who ID",my_ID)
##    sent_money_room .append(my_ID)
##    if my_ID in sent_money_room :
##        print("we already sent money")
##        pass
##
##
##IDS = [1,2,3,4,5,6,7,8,8,5,4,3,5,8,9,10]   # liis integer ah
##sent_money_room = [ ]            # kaydinta ID-yada lacag loo diray
##
##for my_ID in IDS:
##    if my_ID in sent_money_room:
##        print("We already sent money to person with ID", my_ID)
##    else:
##        print("We get money a person who ID", my_ID)
##        sent_money_room.append(my_ID)   # ku dar ID-ga la diro


##storedemail = "nalka@gmail.com"
##storedphone = "612111"
##storedpassword = "25"
##
##email_or_phone = input("Enter email or phone: ")
##
##if email_or_phone == storedemail or email_or_phone == storedphone:
##    pass
##elif email_or_phone != storedemail and email_or_phone != storedphone:
##         print("Your email or phone is incorrect")
##
##         password = input("Enter password: ")
##         if password == storedpassword:
##             print("Welcome!")
##         else:
##             print("Invalid password")
             #pass
# Email and phone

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
           


