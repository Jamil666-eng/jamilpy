Surojdict = {

"x" :"jogli",

"y" :  "pitol",

"z" : "tabu boloi",

"n ": False,

"boyos" : 200,

"kaddo" : ["kacha magso", "Masus"]

}

print(type(Surojdict))

#The dict() Constructor
#It is also possible to use the dict() constructor to make a dictionary.


x = dict( name = "suroj", age = 200, kabar = "kaca magso")

print(x)

z = x.keys()


print(z)
x["name"] = "hagu"

print(x)

#The values() method will return a list of all the 
#values in the dictionary.

o= x.values()

print(o)

#The items() method will return each item in a dictionary, as tuples in a list.

i = x.items()
print(i)

x.update({"z" : 303})

print(x)


x.pop("z")
print(x)

x.popitem()
print(x)

'''del x

print(x)'''

#Print all key names in the dictionary, one by one:
for i in x:
  print(x)

#Print all values in the dictionary, one by one:
for i in x:
    print(x[i])

#Loop through both keys and values, by using the items() method:

for i in x.items():
   print(i) 

#Make a copy of a dictionary with the copy() method:

H = x.copy()

print(H)

#Make a copy of a dictionary with the dict() function:

myfamily = {
  "child1" : {
    "name" : "Emil",
    "year" : 2004
  },
  "child2" : {
    "name" : "Tobias",
    "year" : 2007
  },
  "child3" : {
    "name" : "Linus",
    "year" : 2011
  }
}

print (myfamily) 

#Create three dictionaries, then create one dictionary that will contain the other three dictionaries:

child1 = {
  "name" : "Emil",
  "year" : 2004
}
child2 = {
  "name" : "Tobias",
  "year" : 2007
}
child3 = {
  "name" : "Linus",
  "year" : 2011
}

myfamily1 = {
  "Jamil" : child1,
  "Julu" : child2,
  "jafar" : child3
}

print (myfamily1) 

'''print(myfamily[child1]["name"])
print (myfamily)''' 

for u, obj in myfamily1.items():
   print(u)

for y in obj:
   print(y + ':', obj[y])