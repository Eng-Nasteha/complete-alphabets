# application tell you your index and I can tell your corresponding letter
name=input("Enter you name")
index = int(input("Tell me an index and I can tell you the corresponding letter: "))
letter = input("What letter you I check if your name contains: ")

# Index-ka
if 0 <= index < len(name):
    print("the position of that index is", name[index])
else:
    print("Invalid index")

# Hubinta xarafka
if letter in name:
    print("Yes your name contains the letter", letter)
else:
    print("Sorry your name does not contain the letter", letter)
