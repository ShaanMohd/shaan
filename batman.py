"""
   condition for the game
     KNIFE(K)
     PAPPER(P)
     ROCK(R)
                 KNIFE
                  1. K+K=TIE
                  2. K+P=k
                  3. K+R=R

                  PAPPER
                  1. P+P=tie
                  2. p+K=K
                  3. P+R=P

                  ROCK
                  1. R+R=tie
                  2. R+K=R
                  3. R+P=P         

"""
import random

item_1=["rock","papper","knife"]
user_choice=input("ENTER YOUR choise = rock , papper , knife ==").lower()
if user_choice not in item_1:
    print("invalid choice!please select rock,papper,knife")
else:      
    com_choise=random.choice(item_1)
    print(f" YOUR CHOICE IS  ({user_choice}) and COMPUTER'S CHOICE ({com_choise})")
if com_choise ==user_choice:
    print("BOTH ARE SAME : THE GAME IS DRAW  ⚖️")
elif user_choice == "rock":
    if com_choise == "papper":
        print("COMPUTER WON THE GAME  🏆")
    else:
        print("YOU ARE THE WINNER  🏆")
elif user_choice == "papper":
    if com_choise == "knife":
        print("COMPUTER WON THE GAME  🏆")
    else:
        print("YOU ARE THE WINNER  🏆")
elif user_choice == "knife":
    if com_choise == "rock":
        print("COMPUTER WON THE GAME  🏆")
    else:
        print("YOU ARE THE WINNER  🏆")
                
                


