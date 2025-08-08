class jamil:
  
   def instancemathod(self):
    print("Hello, Jamil! How are you today?")
   
   @classmethod
   def classmethod(cls):
      print("This is a class method for Jamil.")


   @staticmethod
   def staticmethod():
      print("This is a static method for Jamil.")

x = jamil()

x.instancemathod()
jamil.classmethod()
jamil.staticmethod()
