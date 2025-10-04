# random-->tira idil wax kastey noqon kartaa balse waa in ay isku xigin dhaammaan number

import random
user_random=random.randint(2,20)
print(user_random)
pass


#guess game

import random
displayed_No= ""    #i will display No to the variable
counter=1
for No  in range (1,40):
    my_random_No = random.randint(1,10)     #this variable store new random
    if str(my_random_No) in displayed_No:     #check the No before displayed
       # skip
       continue
    else:
        if counter ==11:     #check counter before you can print
            break
        print(my_random_No)   #stored printed No after you display
        displayed_No += str(my_random_No)
        counter ==11                #increment
        
        
    
    



