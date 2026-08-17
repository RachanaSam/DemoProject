#scope of a variable - the location where the variable is declared and can be accessed
#type of scope:local, global
#generaly local scope comes under a function
"""
age = 10
def new_function():
    name ="rachana"
    print(age)
    age=50
    print(name)
    print(age)
new_function()
print(age)
"""
def new_age():
    global age  #keyword "global" is used to make the variable global access
    age=50
    print(age)
new_age()
