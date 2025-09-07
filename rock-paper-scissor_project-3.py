import random

win_count = 0
games_played = 0
computer_Wins = 0

options = ["rock", "paper", "scissor"]

while True:
  
  user_input = input("Rock, Paper or Scissors or if you want to Quit press Q: ").lower()
  if user_input == "q":
    break
  if user_input not in options:
    print("Invalid input, try again.")
    continue

  random_number = random.randint(0,2)
  computer_pick = options[random_number]
  print("Computer Picked", computer_pick)

  games_played += 1

  if user_input == "rock" and computer_pick == "scissor":
    print("You Won")
    win_count += 1

  elif user_input == "paper" and computer_pick == "rock":
    print("You Won")
    win_count += 1

  elif user_input == "scissor" and computer_pick == "paper":
    print("You Won")
    win_count += 1

  else:
    print("You lost")
    computer_Wins += 1

print ("You won", win_count, "times in", games_played, "matches while Computer won", computer_Wins, "times")



  
