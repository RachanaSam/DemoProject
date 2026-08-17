#anonymous function - lamda function
#have many number of parameter but only single expression
#define a function to find square of any number
"""
def squre(a):
    return a*a
print(squre(5))

sq=lambda a:a*a
print(sq(6))

#input 3 number and find the largest one

largest = lambda a,b,c:max(a,b,c)
print(largest(2,3,4))


#input a number check it is even or odd

y = lambda num:"even" if num%2==0 else "odd"
print(y(6))

#lambda with map - applies a function to every element in an iterable
li =[3,4,5,6]
sq = list(map(lambda x:x**2,li))
print(sq)
#lamda with filter - select element in a iterable that satisfies a condition
li =[3,4,5,6]
even = list(filter(lamda x:x%2==0,li))
print(even)

#nested function
def outer_function():
    def inner_function():
        #block of code
    inner_function()
outer_function()
"""
def calculation(a,b):
    def add(a,b):
        return a+b
    def sub(a,b):
        return a-b

    print(add(a,b))
    print(sub(a,b))
calculation(5,6)

