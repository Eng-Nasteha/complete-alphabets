# temperature

Tem = int(input(" Enter temperature: "))
if Tem >=30:
    print("it is hot")
elif Tem >=20:
    print (" it warm")
else:
     print("it cold")
     pass

# score
score = int(input(" Soo geli dhibacaha: "))
if score>=60:
    print("passed")
else:
    print("fail")
    pass
#mean
print("Average of this subject:")
subject_1 = int(input(" Enter subject 1: "))
subject_2 = int(input(" Enter subject 2: "))
subject_3 = int(input(" Enter subject 3 :"))
subject_4 = int(input(" Enter subject 4: "))
mean=int(((subject_1 + subject_2 +subject_3 +subject_4 )/ 4))
Average =mean
if Average ==mean:
    print("your Average is: ",Average)
    if mean>=50:
        print("pass")
    else:
           print("fail")
          
