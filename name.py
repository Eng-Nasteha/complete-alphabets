name=input("Enter your name: ")
index=int(input("tell me your index and i can tell you letter "))
letter=("check your letter")
if 0<= index < len(name):
    print("the position of the letter", name[index])
else:
    print("invalid letter")
    if letter in name:
        print("welcom",letter)
    else:
        print("sorry")
name = input("Enter your name: ")
index = int(input("Tell me your index and I can tell you the letter: "))

if 0 <= index < len(name):
    letter = name[index]   # xarafka index-kaas ku jira
    print("The letter at position", index, "is:", letter)
    
    if letter in name:  # waa run mar walba, sababtoo ah letter waa qayb ka mid ah name
        print("Welcome,", letter)
    else:
        print("Sorry")
else:
    print("Invalid index")
