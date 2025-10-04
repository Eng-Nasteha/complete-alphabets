##storedemail = "nalka@gmail.com"
##storedphone = "612111"
##storedpassword = "25"
##
##email_or_phone = input("Enter email or phone: ")
##
##if email_or_phone == storedemail or email_or_phone == storedphone:
##    password = input("Enter password: ")
##    if password == storedpassword:
##        print("Welcome!")
##    else:
##        print("Invalid password")
##else:
##    print("Your email or phone is incorrect")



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
