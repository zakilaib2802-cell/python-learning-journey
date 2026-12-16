# ==================== Number Guessing Game ====================

# Give the computer the access to choose random number between 1 and 100:
import random as rd 
secret = rd.randint(1,100)

print("========== Number Guessing Game ==========")
 
attempts = 0  
# Compare the secret number and user's number:

while True: # You could use guess != secret instead of True
    attempts += 1 
    guess = int(input("Guess the number (1-100):").strip())
    
    if guess < 1 or guess > 100:
        print("Error: the number is outside the range (1-100)!")
        break

    if guess < secret:
        print("Too low!")

    elif guess > secret:
        print("Too high!")

    else:
        print("Congratulations! You guessed the number!")
        print(f"Attempts: {attempts}")
        break

    
    