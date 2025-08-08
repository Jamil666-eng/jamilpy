import random as jamil

Diceroll = True

while Diceroll: 
   x = input("Wanna play a dice game:[yes/no]")
   print(jamil.randint(1,6)) 
   if x == "yes":
       print(f"your number is ╰(*°▽°*)╯ :  {jamil.randint(1,6)} ")
       continue
   else:
       break