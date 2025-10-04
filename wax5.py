### Tiro soo gali dheh isticmaalaha
##
##
##tirada = int(input("Fadlan geli tiro: "))
##
### Hubi in tiradu tahay dhaban (even) ama kisi (odd)
##if tirada % 2 == 0:
##    nooca = "dhaban"
##else:
##    nooca = "kisi"
##
### Natiijada daabac
##print(f"Tirada aad soo gelisay ee ahayd {tirada} waa {nooca}")
##
##
##

###soo gali dheh user_inPuTka inuu geliyo laba tiro
##tirada1 = int(input("Fadlan geli tirada 1aad: "))
##tirada2 = int(input("Fadlan geli tirada 2aad: "))
##
###Xisaabi tirada weyn iyo tirada yar
##if tirada1 > tirada2:
##    print(f"Labada tiro ee aad soo galisay waxaa weyn {tirada1} waxaana yar {tirada2}.")  
##     
##else:
##    print(f"Labada tiro ee aad soo galisay waxaa weyn {tirada2} waxaana yar {tirada1}.")  



##
###soo gali dheh isticmaalaha 3 tiro
##tirada1 = int(input("Tirada 1aad: "))
##tirada2 = int(input("Tirada 2aad: "))
##tirada3 = int(input("Tirada 3aad: "))
##
###liis samayso siday iskugu xigaan
##tiris = [tirada1, tirada2, tirada3]
##tiris.sort(reverse=True)  # descending order
##
###soo daabac natiijada
##print("Tirooyinka oo isku nidaamsan waa:", tiris)






###soo geli 4 tiro
##t1 = int(input("Tirada 1aad: "))
##t2 = int(input("Tirada 2aad: "))
##t3 = int(input("Tirada 3aad: "))
##t4 = int(input("Tirada 4aad: "))
##
###liis samyso
##tirada = [t1, t2, t3, t4]
##
###Kala sooc (ascending order)
##tirada.sort()
##
###Soo bandhig natiijada
##print("Tirooyinka oo isku nidaamsan waa:", tirada)


##
###soo gali 3 tiro
##t1 = int(input("Tirada 1aad: "))
##t2 = int(input("Tirada 2aad: "))
##t3 = int(input("Tirada 3aad: "))
##
###liis samayso
##tirooyin = [t1, t2, t3]
##
###Kala sooc (si ay u kala yaraadaan)
##tirooyin.sort()
##
###Qaado tirada dhexe
##dhexe = tirooyin[1]
##
###Daabac natiijada
##print(f"Saddexda tiro ee aad soo galisay waxaa tiro dhexaaad noqon karaa {dhexe}.")


#Days of the week


##    
##tirada = int(input("Geli tiro u dhexeysa 1 ilaa 7: "))
##
##if tirada == 1:
##    print("Maalinta waa: sabti")
##elif tirada == 2:
##    print("Maalinta waa: axad")
##elif tirada == 3:
##    print("Maalinta waa: isniin")
##elif tirada == 4:
##    print("Maalinta waa: Talaado")
##elif tirada == 5:
##    print("Maalinta waa: Arbaco")
##elif tirada == 6:
##    print("Maalinta waa: Khamiis")
##elif tirada == 7:
##    print("Maalinta waa: Jimco")
##else:
##    print("Fadlan geli tiro sax ah oo u dhexeysa 1 ilaa 7")



maalin = input("Enter a day of the week: ").lower()

if maalin == "saturday":
    print("In Somali, saturday is sabti.")
elif maalin == "sunday":
    print("In Somali, sunday is axad.")
elif maalin == "monday":
    print("In Somali, monday is isniin.")
elif maalin == "tuesday":
    print("In Somali, Tuesday is Talaado.")
elif maalin == "wednesday":
    print("In Somali, wednesdaY is ARBACO.")
elif maalin == "Thursday":
    print("In Somali, Thursday is Khamiis.")
elif maalin == "friday":
    print("In Somali, friday is Jimco.")
else:
    print("Maalinta aad gelisay sax ma aha.")

