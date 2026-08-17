#Encapsulation means wrapping of variables and methods into a single unit(class) and restricting direct access to some of the object data
#security can be ensured using access modifiers in python
#1. public - can access from anywhere- def function_name():
#2. protected - should be access only within the class and subclass- def _function():
#3. private - can't be access directly outside the class- def __function():
"""
class Student:
    def __init__(self):
        self.name = 'Rachana'
class Child(Student):
    pass

s = Student()
c = Child()
print(s.name)
print(c.name)

#2. protected

class Student():
    def __init__(self):
        self._name = 'Rachana'


s=Student()
print(s._name)

#3.private
class Student():
    def __init__(self):
        self.__name = 'Rachana'
    def display(self):
        print(self.__name)

s=Student()
s.display()
#print(s.__name) since the variable is private cannot be access directly
"""
#getter and setter methods for variables
class Employee:
    def __init__(self):
        self.__salary = 40000
        #getter method
    def get_salary(self):
        return self.__salary
    #setter method
    def set_salary(self,salary):
        if salary>0:
            self.__salary=salary

e = Employee()
print(f"The first salary is {e.get_salary()}")
e.set_salary(50000)
print(f"The updated salary is {e.get_salary()}")

