num=int(input(" soo geli tiro: "))
if num>0:
        print(" tiradu waa togan[positive].",num)
elif num<0:
        print(" tiradu waa taban[negative].",num)
else:
            print("tani waa ebir(0)")
pass
num_str = input("Soo geli tiro: ")

if num_str.lstrip("-").isdigit():   # Hubi in uu tiro sax ah yahay
    num = int(num_str)              # u beddel integer
    if num > 0:
        print("Tiradu waa togan [positive]:", num)
    elif num < 0:
        print("Tiradu waa taban [negative]:", num)
    else:
        print("Tani waa eber (0)")
else:
    print("Soo geli tiro sax ah")
