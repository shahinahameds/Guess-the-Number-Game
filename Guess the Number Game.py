#Number Game
#Computer picks a random number and user keeps guessing it until its correct 
#We are using library called random
import random
# print(random.randint(1,100))
#print random integer between 1 to 100, computer chooses randomly
comp=random.randint(1,100)
tries=0

while True:
#tries=tries+1, for score
    tries+=1        
    hum=int(input("Enter your number:"))
    if comp==hum:
        print(f"Comgratulations, you have won the game in {tries} tries")
#to stop from getting input again
        break          

    elif comp>hum:
        print("Its wrong, guess higher")
    else:
        print("Its wrong, guess lower")