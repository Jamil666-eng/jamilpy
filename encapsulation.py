class jamil():
   def __init__(self, name, age, car):
        self.__name = name
        self.__age = age
        self.__car = car

   def get_info(self):
        return self.__name, self.__age, self.__car

class julu(jamil):
   pass

class jafar(jamil):
   pass

x = julu("jamil", 25, "BMW")
y = jafar("jafar", 30, "Mercedes")

print(*x.get_info())
print(*y.get_info())