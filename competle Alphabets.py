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
