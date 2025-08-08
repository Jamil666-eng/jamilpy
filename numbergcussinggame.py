import random as rm 

RandomNumber = rm.randint(1, 1000)
print("Welcome to the Number Guessing Game!😀🥰")
print("I have selected a random number between 1 and 20. Can you guess it? 🤔")

user_guess = int(input("Guess a number🥰 : "))

if user_guess !=  RandomNumber:
    print("Your guess is incorrect. Let's see if you can guess it right! 😄")
else:
    pass

if user_guess < 1 or user_guess > 20:
    print("Please enter a number between 1 and 20. 😅")
else:
    pass 
    




if user_guess > RandomNumber:
    print("Your guess is too high! Try again yeer.😀")

elif user_guess < RandomNumber:
    print ("Your guess is too low! Try again yeer.😀")

else :
    print("Congratulations! You guessed the number correctly! 🎉😎")

print(f"The random number was {RandomNumber}. Thanks for playing! 😃")
