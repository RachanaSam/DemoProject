#built-in modules are coming with python by default
#No need to install them using pip(python package manager)
#simply import them and start using
#1. math module
"""
import math
print(math.sqrt(64))
#sqrt() is a function which is already defined in math module, here we are invoking it
print(math.pow(2,3))#pow(base,exponent)
print(math.pi)
print(math.e)
print(math.factorial(5))
print(math.ceil(2.3))
print(math.floor(2.3))
from math import factorial, sqrt
print(factorial(5))
from math import *
print(factorial(5))

import random
#2.Random module
from random import randint, randrange, choice, choices
print(randint(1,10))
print(randrange(1,20,2))#final value(20) is excluded
cars = ["BMW","Audi","Benz","Swift"]
print(choice(cars))
print(choices(cars,k=2))
"""
#3.datetime
#import datetime
from datetime import datetime, date, time
current = datetime.now()
print(current)
print(current.year)
print(current.month)
print(current.day)
print(current.hour)
print(current.minute)
print(current.second)
birthday = date(1999,9,10)
print(birthday)



