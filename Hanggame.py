x = input("Enter Your name: ")
Word = "J"

Chance = 1
guessno = []
ends = True

while ends:
    for letter in Word:
        if letter.lower() in guessno:
            print(letter , end = " ")

        else :
            print("__" , end = "")


    user_gyess = input("Guess the letter : ")
    print(f"remember your Chance is {Chance}")

    guessno.append(user_gyess.lower())

    if user_gyess not in Word.lower():
        Chance = Chance - 1
        if Chance == 0:
         
         break
    ends = True 
    for letter in Word:
        if letter not in guessno:
            ends  = False

if ends:
    print(f"{x}, you've won the match... The secret no. is {Word}")

else :
   print("poor men! Tara bas ka nahi ")


