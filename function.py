def my_lallu(kamu):

    print(kamu + "hello kamu")

my_lallu("bokachoda")
my_lallu("bara")
my_lallu("gar marani")

def my_lallu(jamil,julu):

# This function expects 2 arguments, and gets 2 arguments:
  print( jamil + " holo " + julu)

my_lallu("jamil","valo")
   

def my_lallu(*friend):
   
   print("the best friend of mine is😀😀 " + friend[2])


my_lallu("kalu","jogli","kutta")


def my_lallu(country = "india"):
   
 print("Ami "+ country + " thaka bara😀" )

my_lallu("arab")
my_lallu("pluto")
my_lallu("jupiter")
my_lallu()

def my_lallu(garalvander):

  for a in garalvander:
   print(a)

jamil = ["bokachoda","bal choda", "garmarani"]

my_lallu(jamil)

#To let a function return a value, use the return statement:

def my_lallu(x):
  return 89  *  x 

print(my_lallu(90))
print(my_lallu(78))
print(my_lallu(56))

#function definitions cannot be empty, but if you for some reason have a function definition with no content, put in the pass statement to avoid getting an error.
def my_lallu(x):
  pass

#To specify that a function can have only keyword arguments, add *, before the arguments:

# You can combine the two argument types in the same function.

# Any argument before the / , are positional-only, and any argument after the *, are keyword-only.

def my_function(a, b, /, *, c, d):
  print(a + b + c + d)

my_function(5, 6, c = 7, d = 8)

# #Recursion is a common mathematical and programming concept. It means that a function calls itself. This has the benefit of meaning that you can loop through data to reach a result.

# The developer should be very careful with recursion as it can be quite easy to slip into writing a function which never terminates, or one that uses excess amounts of memory or processor power. However, when written correctly recursion can be a very efficient and mathematically-elegant approach to programming.

# In this example, tri_recursion() is a function that we have defined to call itself ("recurse"). We use the k variable as the data, which decrements (-1) every time we recurse. The recursion ends when the condition is not greater than 0 (i.e. when it is 0).

# To a new developer it can take some time to work out how exactly this works, best way to find out is by testing and modifying it.

def my_lallu(l):
  if (l > 0) :
   foohol = l + my_lallu(l - 1)
   print(foohol)
  else:

   foohol = 0
  return foohol

print("foohol is :")

my_lallu(9)
 
 # The lambda function is a small anonymous function that can take any number of arguments, but can only have one expression. It is often used for short, throwaway functions.

x = lambda a,b,c,d: a + b / c + d

print(x(5,7,2,3))


