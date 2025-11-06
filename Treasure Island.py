print('''
        ,d                                                                       
  88                                                                       
MM88MMM 8b,dPPYba,  ,adPPYba, ,adPPYYba, ,adPPYba, 88       88 8b,dPPYba,  
  88    88P'   "Y8 a8P_____88 ""     `Y8 I8[    "" 88       88 88P'   "Y8  
  88    88         8PP""""""" ,adPPPPP88  `"Y8ba,  88       88 88          
  88,   88         "8b,   ,aa 88,    ,88 aa    ]8I "8a,   ,a88 88          
  "Y888 88          `"Ybbd8"' `"8bbdP"Y8 `"YbbdP"'  `"YbbdP'Y8 88          
                                                                           
                                                                           
                                                               
           88           88                                 88  
           ""           88                                 88  
                        88                                 88  
 ,adPPYba, 88 ,adPPYba, 88 ,adPPYYba, 8b,dPPYba,   ,adPPYb,88  
a8P_____88 88 I8[    "" 88 ""     `Y8 88P'   `"8a a8"    `Y88  
8PP""""""" 88  `"Y8ba,  88 ,adPPPPP88 88       88 8b       88  
"8b,   ,aa 88 aa    ]8I 88 88,    ,88 88       88 "8a,   ,d88  
 `"Ybbd8"' 88 `"YbbdP"' 88 `"8bbdP"Y8 88       88  `"8bbdP"Y8 ''')
print("Welcome to Treasure Island, Your mission is to find the treasure")
Direction = input("which way you want to go? Left or Right").lower().title()
if Direction == "Right":
    Action=print("Fall into a hole. Game Over.")
elif Direction == "Left":
    Action = input("Do you want to Swim or Wait?").lower().title()
    if Action == "Swim":
        print("Attacked by trout. Game Over.")
    elif Action == "Wait":
        Door = input("Which door you want to choose? Red, Blue or Yellow").lower().title()
        if Door == "Red":
            print("Burned by fire. Game Over.")
        elif Door == "Blue":
            print("Eaten by beasts. Game Over.")
        elif Door == "Yellow":
            print("You Win!")
        else:
            print("You chose a door that doesn't exist.")
else:
    print("Game Over.")
