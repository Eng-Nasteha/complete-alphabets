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
           

