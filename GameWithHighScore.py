# WRITE A CODE IN PYTHON TO CREATE A GAME SNACK WATER AND GUN.

import random


def HighScore():
    


def Game():

    UserDic = {
            0 : "s",
            1 : "w",
            2 : "g",
        }

    reverseDic = {
            0 : "Snack",
            1 : "Water",
            2 : "Gun",
    }

    computer = random.choice([0, 1, 2])

    print("Select one in following >>>\n1: Snack type '0'.\n2: Water type '1'.\n3: Gun type '2'.")

    UserChoice  = int(input("Enter Your Choice :"))      # User choose here 

    #user = UserDic(UserChoice)

    print(f"You Choose {reverseDic[UserChoice]}.\nComputer choose {reverseDic[computer]}") 

    if computer == UserChoice:
        print("DRAW...!")

    else:
        if computer == 0 and UserChoice == 1:
            print("Computer Wins.")

        elif computer == 0 and UserChoice == 2:
            print("You Win..")

        elif computer == 1 and UserChoice == 0:
            print("You Wins..")

        elif computer == 1 and UserChoice== 2:
            print("Computer Wins..")

        elif computer == 2 and UserChoice == 0:
            print("Computer Wins..")

        elif computer == 2 and UserChoice == 1:
            print("You Wins..")

        else:
            print("Something Went Wrong...!")



print(">>>>> WELCOME TO GAME <<<<<")
print("\n Menu >>>\n1: Start Game\n2: Exit")

choice1 = int(input("Enter your Choice:"))

if choice1 == 1:
    Game()
else:
    print("Exiting game....")