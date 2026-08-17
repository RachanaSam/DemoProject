#Destructor is a special method that is automatically called when an object is about to be destroyed or deleted from the memory
#eg: closing a file, closeing DB connection
#structure of destructor
class Student:
    name="Rachana"
    def __init__(self,first_name):
        self.first_name=first_name
      print("Student created")
    def __del__(self):
        print(f"{self.first_name} deleted")
        print("Student deleted")
s1 = Student("Archana")
s2 = Student("Rani")
print(s1.name)
del s1  #delete object
del s2
print(s1.name)