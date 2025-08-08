import random

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

# Initialize the number of attempts
attempts = 0

# Maximum number of attempts allowed
max_attempts = 5

print("Welcome to the Number Guessing Game!")
print(f"Ready to play? Guess my number (between 1 and 100). You have {max_attempts} attempts.")

while attempts < max_attempts:
    try:
        # Get the player's guess
        guess = int(input("What's your guess? "))
        
        # Check if the guess is within the valid range
        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100.")
            continue
        
        # Increment the number of attempts
        attempts += 1
        
        # Check if the guess is correct
        if guess == secret_number:
            print(f"That's it! You guessed my number, {secret_number}, in {attempts} attempts.")
            break
        elif guess < secret_number:
            print("Guess higher!")
        else:
            print("Guess lower!")
        
        # Check if the player has used all attempts
        if attempts == max_attempts:
            print(f"That's all, folks! You've used all your attempts. The correct number was {secret_number}.")
    except ValueError:
        print("Invalid input. Please enter a valid number.")

print("Game over. Thanks for playing 😀 ")