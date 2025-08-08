class jamil():
   def __init__(self, name , age, car):
    
      self.name = name
      self.age = age
      self.car = car

class julu(jamil):
   pass

class jafar(jamil):
   pass

x = julu("jamil", 25, "BMW")
y = jafar("jafar", 30, "Mercedes")

print(x.name, x.age, x.car)
print(y.name, y.age, y.car)
