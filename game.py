import sys
print("")
print("enter...\n1 for rock,\n 2 for paper, or \n3 for scissors:\n\n")

playerchoice = input("Enter your choice: ")
player = int(playerchoice)

import random

if player < 1 or player > 3:
    sys.exit("you must enter 1 , 2 or 3.")

computerchoice = random.choice([1, 2, 3])
computer = int(computerchoice)

print("")
print("you chose: " + str(player) + ".")
print("python chose: " + str(computer) + ".")
print("")
if player == computer:
    print("it's a tie!")
elif player == 1 and computer == 2:
    print("python wins!") 
elif player == 1 and computer == 3:
    print("you win!")
elif player == 2 and computer == 1:
    print("you win!")
elif player == 2 and computer == 3:
    print("python wins!")
elif player == 3 and computer == 1:
    print("python wins!")
elif player == 3 and computer == 2:
    print("you win!")
    exit()
else:
    print("something went wrong, please try again.")
    print("you chose: " + str(player) + ".")
    print("python chose: " + str(computer) + ".")
    sys.exit("you must enter 1 , 2 or 3.")
    print("goodbye!")
    print("")
    sys.exit()
    print("goodbye!")
    print("")
    
    
    
    