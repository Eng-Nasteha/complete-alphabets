# Frequency of letter or number

alpha_num = 'abcdefghijklmnopqrstuvwxyz0123456789'
user_input = input("Enter letters or numbers, then I will tell the frequency: ")

checked = ""   # xarfo hore loo xisaabiyay

for letter in user_input:
    if letter in alpha_num:
        if letter not in checked:  # haddii aan hore loo xisaabin
            count = user_input.count(letter)
            print("-->", letter, ":", count)
            checked += letter
    else:
        print("Invalid input:", letter)
