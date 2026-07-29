# # Project 1: Snake, Water Gun Game.

# '''
# 1  for snake
# -1 for water
# 0 for gun
# '''

# computer = -1
# print("""s for snake
# w for water
# g for gun""")

# youStr = input("Enter your Choice : ")
# youDict = {"s" : 1,"w" : -1,"g" : 0}
# you = youDict[youStr]

# if(computer == -1 and you == 1):
#     print("You Win!")
# elif(computer == -1 and you == 0):
#     print("You Lose")
# elif(computer == 1 and you == -1):
#     print("You Lose")
# elif(computer == 1 and you == 0):
#     print("You Win")
# elif(computer == 0 and you == -1):
#     print("You Win")
# elif(computer == 0 and you == 1):
#     print("You Lose")

# else:
#     print("Somrthing went Wrong!")


import random

'''
1  = Snake
-1 = Water
0  = Gun
'''

computer = random.choice([1, -1, 0])

print("""Choose:
s for Snake
w for Water
g for Gun
""")

youStr = input("Enter your choice: ").lower()

youDict = {
    "s": 1,
    "w": -1,
    "g": 0
}

if youStr not in youDict:
    print("Invalid Choice!")
else:
    you = youDict[youStr] #Convert the user's choice into a number

    print(f"Computer chose: {computer}")
    print(f"You chose: {you}")

    if computer == you:
        print("It's a Draw!")

    elif computer == -1 and you == 1:
        print("You Win!")

    elif computer == -1 and you == 0:
        print("You Lose!")

    elif computer == 1 and you == -1:
        print("You Lose!")

    elif computer == 1 and you == 0:
        print("You Win!")

    elif computer == 0 and you == -1:
        print("You Win!")

    elif computer == 0 and you == 1:
        print("You Lose!")