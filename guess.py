import random

num = random.randint(1,10)
        
while True:
    user =int(input("Guess:"))
        
    if user == num :
        print("you guessed it correct")
        break 
    elif user > num:
        print("too high")
    else:
        print("too low")
            
