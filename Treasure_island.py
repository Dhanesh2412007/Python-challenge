while True:
    print(r'''
    *******************************************************************************
              |                   |                  |                     |
     _________|________________.=""_;=.______________|_____________________|_______
    |                   |  ,-"_,=""     `"=.|                  |
    |___________________|__"=._o`"-._        `"=.______________|___________________
              |                `"=._o`"=._      _`"=._                     |
     _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
    |                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
    |___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
              |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
     _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
    |                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
    |___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
    ____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
    /______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
    ____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
    /______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
    ____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
    /______/______/______/______/______/______/______/______/______/______/_____ /
    *******************************************************************************
    ''')
    print("Welcome to Treasure Island.")
    print("Your mission is to find the treasure.")
    choice1 = input('You\'re at a crossroad,where do you want to go? "Left" or "right". ').lower()

    if choice1 == "left":
        choice2 = input(
            "You've come to a lake, there is an island in the middle of the lake. Type \"wait\" to wait for a boat. Type \"Swim\" to swim.  ").lower()
        if choice2 == "wait":
            choice3 = input('You arrived at the island unarmed.'
                            "There is a house with three doors. one red,"
                            "one yellow and  one Blue."
                            "Which colour do you choose? ").lower()
            if choice3 == "red":
                print("You Burned with fire. Game over!!\a")
            elif choice3 == "Blue":
                print("you are Eaten by Beasts. Game over!!\a")
            elif choice3 == "yellow":
                print("Congratulations! You Won!!\a")
            else:
                print("Sorry, you lost. Game over!!\a")

        else:
            print("you got Attacked by an angry trout. Game over!!\a")
    else:
        print("You fell into a hole.Game over!!\a")
