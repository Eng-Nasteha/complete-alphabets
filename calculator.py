#calculator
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
