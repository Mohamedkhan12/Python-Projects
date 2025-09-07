print("Welcome to my Computer Quiz")
play= input("Do u want to Play? (Yes/No): ")

score = 0

if play.lower() == "yes":
    print("Okay lets play")
else:
    exit()  

answer = input("What does CPU stands for? ")
if answer.lower() == "central processing unit":
  print('Correct!')
  score += 1
else:
   print('Incorrect!')

answer = input("What does GPU stands for? ")
if answer.lower() == "graphics processing unit":
  print('Correct!')
  score += 1
else:
   print('Incorrect!')

print('you got ' + str(score) + ' marks!')
