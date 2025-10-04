# Email and phone

stored_Email = ("2538")
print("Enter your Email")
for number_of_attempt in range(3):
    user_Email = input()
    if user_Email == stored_Email:
        print("your pin is correct")
    else:      
      
        print("incorrect Email ,No more attempts")
           

