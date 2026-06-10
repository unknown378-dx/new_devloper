import random
option = ["rock" , "paper" , "scissor"]
winner = 5
life = 20
live = 0
win_point = 0
print("\n1. play\n2. rule]\n3. exit")
choice = input("1/2/3(choose no)")
if choice == "3":
   print("goodbye")
elif choice == "2":
     print("\n1.Rock beats Scissors. Scissors beats Paper. Paper beats Rock\n2.you every win add 1 point\n3.every loss you sub 1 point\n4. when you win 5 times then you make a winner")
elif choice == "1":
     while True:
          computer = random.choice(option)
          print(f"{option}")
          choose = input("write")
          if choose == computer:
             print("draw")
             win_point = win_point + 0
             live = live +1 
             print(f"{win_point}")
          elif (choose == "rock" and computer == "scissors") or \
               (choose == "scissors" and computer == "paper") or \
               (choose == "paper" and computer == "rock"):
               print("you win")
               win_point = win_point + 1
               live = live + 1
               print(f"winpoint = {win_point}")
          else:
              print("computer jeet gaya")
              win_point = win_point - 1
              live = live + 1
          if win_point == winner:
             print("you_winner")
             print(f"winner = {win_point}")
             break
          elif live >= life:
               print("you lose")
               print(f"life = {live}")
               break
