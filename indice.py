name = input("Please enter the name: ")
alphabets = "abcdefghijklmnopqrstuvwxyz"

for letter in name.lower():   # loop through each letter
    if letter in alphabets:   # check if it is a valid alphabet
        index = alphabets.index(letter)+1   # +1 si A = 1 halkii uu 0 ka ahaan lahaa
        print(f"{letter} => {index}")
