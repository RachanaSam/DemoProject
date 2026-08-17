"""
def addition(a, b):
    print(a + b)


addition(10, 20)

# values- arguments
# variables- parameters
# a = 10
# b = 20
# print(a+b)

# print("heloooooooooo")

#built in functions - print(),len(),input(),max(), min(), sum(), type(), range()
#parameterized function
def student(name,age,location):
    location="Ireland"
    print(f'Name of student is {name} {age}{location}')

#multiple parameterized function
student("Rachana",20,"Ireland")
#Arguments -all datatypes

def data(name,age,hight,gender,phone,email,location):

  print(f"second email is {email[1]}")
data("rachana",20,3.14,True,[456789,123456],("r@gmail.com","y@gmail.com"), {"state":"kerala","dist":"TVM"})

#default arguments
def student(name,grade = "5th grade"):
    print(name,grade)

student("Rachana")
student("Rani")
student("Anu","6th grade")

#keyword arguments
def student(location,name,age):
    print(location,name,age)
student(name="Rachana",age=30,location="Ireland")

#arbitory argument(*args)- unknown number of positional aguments
def student(*data):
    print(data)
    print(data[1])
student("rachana",30,True)

#keyword arguments(**kwargs)- unknow number of keyword arguments
def student(**data):
   print(data)
   print(data["location"])
student(name="Rachana",age=30,location="Ireland")

#Return statement
def student():
    name="Rachana"
    print(name)
student()

def student():
    return "Rachana"

name = student()
print(f"value return from function{name}")

def student():
    return "Rachana",30
name,age = student()
print(name,age)

def calculation(a,b):
   sum = a+b
   diff = a-b
   prod = a*b
   return sum,diff,prod
s,d,p=calculation(10,20)
print(f"sum is {s},diff is {d},prod is {p}")
"""
def calculation(a,b):
   sum = a+b
   diff = a-b
   prod = a*b
   print( sum,diff,prod)
calculation(10,20)
