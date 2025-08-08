
x2 = [1,2,3,4,5]

x2.append(80)

print(x2)

x2.insert(2,5)

print(x2)


#remove list item

x1 = ["jamil", "julu", "jafar","nafisa"]

x1.remove("jamil")

print(x1)

#remove list item using pop mathod

x1.pop()

print(x1)

#remove list item using del mathod

del x1[1]

print(x1)

#remove list item using clear mathod

x2.clear()

print(x2)

#list comprehention

x = [1,2,3,45,6,]

for i in x:
    print(i * 2)

x1 = [1,2,3,45,6,]

x2 =[i * 2/2 for i  in x1 ]

print(x2)


