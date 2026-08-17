# Inheritance
# :It is the process of acquiring the properties and methods
# of one class into another class
# Parent Class [Base Class / Super Class] and
# Child Class [Derived Class/ Sub Class]

# Types of Inheritance
# 1) simple inheritance - 1 Parent Class & 1 Child Class
"""
class Parent:
    def __init__(self):
        print("parent constructor")
    job="teacher"
    def new_fun(self):
        print("parent function output")
class Child(Parent): #object of Child can access Parent Class

    def __init__(self):
        super().__init__()
        print("child constructor")
    def new_fun(self):
        super().new_fun() # go to new_func() in parent class
        print(" child function output")

c1=Child()  #constructor invoking
print(c1.job)
c1.new_fun()
# constructor over riding : methods of same name come in both
# parent class and child class
# super() method:: parent class method got priority [not attributes]
# self---means the object of the current class [Child Class]
# super--means the parent of the current class [Child Class]

class Parent:
    job="teacher"
class Child(Parent):
    job="student"
c1=Child()
p=Parent()
print(c1.job)
print(p.job)

# 2) multiple inheritance - more than 1 parent & 1 child
class A:
    pass
    def new_A(self):
        pass
class B:
    def new_B(self):
            pass
class C(A,B):  #[obj,A, B]
    def new_C(self):
            pass
c1=C()
c1.new_C()
c1.new_B()
c1.new_A()

# immediete parent of C --> A
# MRO (method resolution Order): order in which python searches for the classes
# what is the search path of python? MRO [methods & attributes in classes]
# 3)multilevel inheritance
# Here one class inherits from another class, and a third class inherits from the
# second class. inheritance happens in multilevel
class GrandParent:
    def __init__(self):
        print('grand parent constructor')
class Parent(GrandParent):
    pass
    def __init__(self):
        super().__init__()
        print('parent constructor')
class Child(Parent):
    def __init__(self):
        super().__init__()
        print('child constructor')
c=Child()
#4)hierarchical inheritance - multiple child classes inherit from a single parent
class parent():
    pass
class child1(parent):
    pass
class child2(child1):
    pass
class child3(child2):
    pass
# Base class
class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def display_details(self):
        print(f"Employee ID : {self.emp_id}")
        print(f"Name        : {self.name}")
        print(f"Salary      : {self.salary}")


# Child class 1
class Developer(Employee):
    def write_code(self):
        print(f"{self.name} is writing Python code.")


# Child class 2
class Tester(Employee):
    def test_code(self):
        print(f"{self.name} is testing the application.")


# Child class 3
class HR(Employee):
    def salary_calc(self):
        print(f"{self.name} processed the salary of ₹{self.salary}.")


# Creating objects of child classes
dev = Developer(101, "Amal", 40000)
tester = Tester(102, "Anu", 35000)
hr = HR(103, "Rahul", 50000)

print("Developer Details")
dev.display_details()
dev.write_code()

print("\nTester Details")
tester.display_details()
tester.test_code()

print("\nHR Details")
hr.display_details()
hr.salary_calc()
"""
# 5) hybrid inheritance (customized)
# combination of either simple, multiple, mulitlevl & hierarchical
# /////////////////////////////////////////////////////////

# method overloading and  method overriding[inheritance] [concepts in oops]

# method overriding- means a child class defines a method with
# the same name and parmeters as one in its parent class.
# can be executed both methods using super() [priority go for parent class]


# method overloading - in a class, creating multiple methods with same name but
# different parameter list
# python by default does not support method overloading:
# can be implemented using: 1) default arguments 2) variable length arguments
#1) default arguments
class Calculator():
    def add(self,a=0,b=0):
        print(a+b)
c= Calculator()
c.add()  #nonparameterised 0+0
c.add(10) #single paramter 10+0
c.add(10,20)  #10+20

# form --first name , middle name, last name

class Info():
    def display(self,first,middle="",last_name=''):
        print(first+middle+last_name)
i=Info()
i.display("Anjali")

# 2) variable length arguments
class Calculator():
    def add(self,*numbers):
        print(sum(numbers))
c=Calculator()
c.add(10)
c.add(10,20)
c.add(10,20,30)