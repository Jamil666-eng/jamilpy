x = 100
y =78

if y > x:
    print("x is less then y....")

elif x == y:
  print("x is equal to y ")

else:
  print("x is greater than y ")

#One line if statement:

if x > y : print("hi")

#One line if statement:

a = 2
b = 85
c = 1

print("kala") if a < b else  print("t") if a == b else print("valo")

#The and keyword is a logical operator, and is used to combine conditional statements:

if a < b and a < c:  print("both conditions are True")

#The or keyword is a logical operator, and is used to combine conditional statements:

if a < b or a < c:  print("at least one  conditions are True")

#The not keyword is a logical operator, and is used to reverse the result of the conditional statement:

if  not a < b and a < c:  print("not")

#You can have if statements inside if statements, this is called nested if statements.

if a > 10 :
   print("hi")

   if a < 40: 
      print("hahaha")

   else:
     print("sala😔")


#if statements cannot be empty, but if you for some reason have an if statement with no content, put in the pass statement to avoid getting an error.

a = 0

b = 0

if a > b:
   pass

else :
   print("kuch ha gi🤨🤨")