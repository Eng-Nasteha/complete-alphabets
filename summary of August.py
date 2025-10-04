#1. even or odd number
print ("Enter number")
user =int (input())
if user %2==0 :
    print("entering number is Even number")
else:
        print("entering number is Odd number")
        pass
#2. Ascending order
print("Enter numbers :")
user_input = input()   
numbers = list(map(int, user_input.split()))

# marka hore kala saar yar ilaa weyn
numbers.sort()

# kadib dib u rog (weyn ilaa yar) adigoon isticmaalin reverse=True
ascending = numbers[::+1]

print("Midka ugu yar  ilaa kan ugu weyn :", ascending)
pass

#3.  Descending order
print("Enter numbers separated by space:")
user_input = input()   # tusaale: 33 55 22
numbers = list(map(int, user_input.split()))

# marka hore kala saar yar ilaa weyn
numbers.sort()

Ascending_order= numbers[::-1]

print("Midka ugu weyn ilaa kan ugu yar:", descending)
pass
# User input
char = input("Geli hal xaraf: ")

# Hubi in la geliyey hal xaraf oo keliya
if len(char) != 1 or not char.isalpha():
    print("Fadlan geli HAL xaraf oo sax ah.")
else:
    #4. Shaqallo
    vowels = "aeiouAEIOU"
    
    if char in vowels:
        print(f"{char} waa shaqal.")
    else:
        print(f"{char} waa shibbane.")
#6. days of the week

# Barnaamijka wuxuu sheegaa maalinta toddobaadka marka tiro la geliyo (1-7)

# Liiska maalmaha
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

# Soo galinta user
try:
    number = int(input("Gali tiro u dhexeysa 1 ilaa 7: "))

    if 1 <= number <= 7:
        # Maalinta saxda ah
        print("Tirada aad gelisay waxay u dhigantaa:", days[number _1])
    else:
        print("Fadlan geli tiro u dhexeysa 1 ilaa 7 kaliya.")
pass
# 7. Qaamuus
# Dictionary English → Somali
days_translate = {
    "Monday": "Isniin",
    "Tuesday": "Talaado",
    "Wednesday": "Arbaco",
    "Thursday": "Khamiis",
    "Friday": "Jimco",
    "Saturday": "Sabti",
    "Sunday": "Axad"
}

# User input
day.lower() = input("Enter a day of the week (e.g., Monday): ")

# Tarjumid
if day in days_translate:
    print(f"In Somali, {day} is {days_translate[day]}.")
else:
    print("Invalid day, please enter a valid English day name.")

    # User input
num = input("Geli tiro: ")

# Hubi in input-ku uu yahay tiro
if num.lstrip("-").isdigit():
    num = int(num)
    
    if num > 0:
        print(f"{num} waa tiro togane (positive).")
    elif num < 0:
        print(f"{num} waa tiro tabane (negative).")
    else:
        print("Tani waa eber (0).")
else:
    print("Fadlan geli tiro sax ah, xaraf lama aqbalo!")
        #9. month

# Liiska bilaha sanadka
months = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

# Adeegsadaha ka codso inuu soo galo tiro u dhexeysa 1 iyo 12
try:
    month_number = int(input("Fadlan geli tiro u dhexeysa 1 ilaa 12: "))
    
    if 1 <= month_number <= 12:
        # Soo bandhig bisha ku beegan tirada uu adeegsaduhu soo galay
        print(f"Bisha aad dooratay waa {months[month_number - 1]}")
    else:
        print("Fadlan geli tiro sax ah oo u dhexeysa 1 ilaa 12.")
except ValueError:
    print("Fadlan geli tiro sax ah.")

pass
    # 10.calculator
print("xisaabyada fudud:")
print("1. iskudar (+) ")
print("2. kalajar (-) ")
print("3. iskudhufasho (*) ")
print("4. isku qaybin(/) ")
print("5. Jibaarka (^)")
operatar=input("dooro hawlgalka (1/2/3/4/5): ")
#isticmaalaha wuxu soogilinyaa lawo tiro
num1=float(input("fadlan soo gali tirada koowaat:"))
num2=float(input("fadlan soo gali tirada lawaat:"))
#inticmaalaha wuxu dooranaya hawlgalka
if operatar=="1":
    print(num1 + num2 )
elif operatar=="2":
        print(num1-num2)
elif operatar=="3":
    print(num1*num2)
elif operatar=="4":
    print(num1/num2)
elif   operatar=="5":
    print(num1**num2)
else:
    print("waa qalad : fadlan kowaan 1,2,3,4,")


except ValueError:
    print("Fadlan geli tiro sax ah.")
