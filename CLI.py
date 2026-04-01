import random
print("Welcome to the guessing the game!!!\n Guess the secret number between 1 and 100.")   
replay = "yes"
while replay.lower() in ["yes", "y"]:
 secret = random.randint(1,100)
 attempts = 0
 diff = input("Choose the difficulty level:\n1. Easy\n2. Medium\n3. Hard\n Enter your choice(1/2/3): ")
 if diff.lower() == "1":
  max_attempts = 15
 elif diff.lower() == "2":
  max_attempts = 7 
 elif diff.lower() == "3": max_attempts = 3
 else:       
  print("Invalid choice. Defaulting to Medium difficulty.")
  max_attempts = 7
 win = False 
 while attempts < max_attempts:
  try: 
   guess = int(input("Enter a number between 1 and 100: "))
  except ValueError:
   print("Invalid input. Please enter a valid number.")
   continue 
  if guess<1 or guess>100:
   print("Please stay between 1 and 100")
   continue
  attempts += 1
  if guess > secret:
    print("Too high, guess lesser")
  elif guess < secret:
    print("Too low, guess higher")
  else:
    print("Bingo!! Good guess")
    win = True
    break
 if win:
  score = max_attempts - attempts + 1
  print("Congratulations! You have guessed the number in", attempts, " attempts. Your score is ", score)
 else:
  print("Better luck next time. The secret number was ", secret) 
 replay = input("Do you wanna play again? (yes/no): ")
else: 
 print("Thanks for playing! Goodbye!")  
 exit()