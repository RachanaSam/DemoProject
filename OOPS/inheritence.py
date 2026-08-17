#single inheritance - one child class inheriting one parent class
#parent class =  base class, super class
#child class - derived class, sub class
"""
class Parent:
    name="parent"
    def job(self):
        print("parent is working as a teacher")

class Child(Parent):
    pass
c1= Child()
print(c1.name)
c1.job()

#constructor inheritance

class Parent:
    def __init__(self):
        print("Parent constructor")

class Child(Parent):
    def __init__(self):
       super().__init__()
       print("Child constructor")
c1= Child()
#child constructor override parent constructor this is called method overridding
#overriding can be handle using super()
"""
class Parent:
    def hello(self):
        print("Parent hello")
class Child(Parent):

    def hello(self):
        super().hello()
        print("Child hello")
c1 = Child()
c1.hello()