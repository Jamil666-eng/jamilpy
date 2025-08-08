x ={1,2,3,"3",45,6,7,"jamil", True}
print(x)

print(len(x))

#Acsess set items
for i in x:
    print(i)
#True and 1 is considered the same value:
x  = {1,True}
print(x)

#False and 0 is considered the same value:

x = {0,1,False}
print(x)

# if "phi" is present in the set:


print(-12 in x)


#Add an item to a set, using the add() method:

y = {"jamil","julu"}

x.add("jamila")

print(x)

#Add elements from r into y:

def new_func():
    y = {"jamil","julu"}

    r = {"lily the love"}

    y.update(r)

    print(y)

new_func()

#Add elements of a list to at set:

y = {"jamil","julu"}

r = ["lily the love"]

y.update(r)
print(y)

#Remove Item

#To remove an item in a set, use the remove(), or the discard() method.
y = {"jamil","julu"}

y.remove("julu")
print(y)
y.discard("jamil")
print(y)

#Note: If the item to remove does not exist, remove() will raise an error.


#Remove a random item by using the pop() method:

y = {"jamil","julu"}

print(y.pop())

#The clear() method empties the set:

y = {"jamil","julu"}

y.clear()

print(y)

#The del keyword will delete the set completely:

'''y = {"jamil","julu","kalu"}

del y 

print(y)'''
 #this will raise an error
 #because the set no longer exists

# You can loop through the set items by using a for loop:


y = {"jamil","julu","kalu"}


for i in y:
    print(i)

#There are several ways to join two or more sets in Python.

#The union() and update() methods joins all items from both sets.

#The intersection() method keeps ONLY the duplicates.

#The difference() method keeps the items from the first set that are not in the other set(s).

#The symmetric_difference() method keeps all items EXCEPT the duplicates.


y = {"bcoIFBO",
     "GUBWRBGPGB"
     "fbpubg"}

b = {"gboirGO"}

n = {2,4,5,6,7,}

p ={9,0,8}



z= y.union(b)
#You can use the | operator instead of the union() method, and you will get the same result.
z = y | b

print(z)

#Join multiple sets with the union() method:

z= y.union(b,p,n)

#or
z = y | b |p |n

print(z)

#Join a Set and a Tuple

x = {4,5,6}

j = (759,4585)

l = x.union(j)
print(l)

#The update() method inserts all items from one set into another.

#The update() changes the original set, and does not return a new set.

x.update(j)

print(x)

#Note: Both union() and update() will exclude any duplicate items.

#The intersection() method will return a new set, that only contains the items that are present in both sets.

x = {"jamil","jafar"}

y = {"kalo", "jamil"}

p = x.intersection(y)
print(p)

#You can use the & operator instead of the intersection() method, and you will get the same result.
p = x & y

print(p)

#Note: The & operator only allows you to join sets with sets, and not with other data types like you can with the intersection() method.

#The intersection_update() method will also keep ONLY the duplicates, but it will change the original set instead of returning a new set.


x = {"jamil","jafar"}

y = {"kalo", "jamil"}

x.intersection_update(y)

print(x)

#The difference() method will return a new set that will contain only the items from the first set that are not present in the other set


x = {"jamil","jafar"}

y = {"kalo", "jamil"}

h = x.difference(y)
#or h = x - y
print(h)

#The difference_update() method will also keep the items from the first set that are not in the other set, but it will change the original set instead of returning a new set.


x = {"jamil","jafar"}

y = {"kalo", "jamil"}

h = x.difference_update(y)

print(h)

#The symmetric_difference() method will keep only the elements that are NOT present in both sets.

x = {"jamil","jafar"}

y = {"kalo", "jamil"}


o  = x.symmetric_difference(y)
#or  o = x ^ y 

#The symmetric_difference_update() method will also keep all but the duplicates, but it will change the original set instead of returning a new set.
u  = x.symmetric_difference_update(y)

print(o)
print(u)




