import random
import os

# 1. Load the current high score if it exists
if os.path.exists("highscore.txt"):
    with open("highscore.txt", "r") as file:
        high_score = int(file.read().strip())
    print(f"🏆 Current High Score to beat: {high_score} attempts!")
else:
    high_score = 999  # No high score yet, set a high default
    print("🏆 No high score recorded yet. Set the first record!")

secret_number = random.randint(1, 100)
guess = None
attempts = 0
MAX_ATTEMPTS = 7

print(f"\nI'm thinking of a number between 1 and 100. Can you guess it in {MAX_ATTEMPTS} tries?")

while guess != secret_number:
    try:
        guess = int(input("Enter your guess: "))
    except ValueError:
        print("⚠️ Oops! That's not a valid number. Please enter digits only.")
        continue 
    
    attempts += 1
    
    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print(f"\n🎉 Correct! You won in {attempts} attempts!")
        
        # 2. Check for a new High Score
        if attempts < high_score:
            print("🥇 NEW HIGH SCORE! Outstanding job!")
            with open("highscore.txt", "w") as file:
                file.write(str(attempts))
        break
        
    if attempts == MAX_ATTEMPTS:
        print(f"\n😢 Game Over! You've run out of tries. The number was {secret_number}.")
        break