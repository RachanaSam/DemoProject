#iterables - s
# string,list, tuple,dictionary, range of number
#range(10) end to complete a line
#range(n)   numbers are 0 to n-1
#range(1, n) numbers are 1 to n-1
#range(1,n,step) numbers starts from 1 to n-1 but alternative numbers
#range (1,8,2)     1,3,5,7

#iterate first 10 natural numbers using for loop
"""
for i in range(1,11):
    print(i)

for i in range(1,11):
    print(i,end = "  ")

#Iteration of string
str1 ="hello world"
print(str1.split())
for i in str1:
    print(i)
for i in str1.split():

#iteration of list
li = [5,8,9]
for i in li:
    print(i)

#iteration of Tuple
tu =(5,8,9)
for i in tu:
    print(tu)
    print(i)
"""
#iteration of dectionary
d={"a":1,"b":2,"c":3}
for i in d.items():
    print(i)

#method2
for key,value in d.items():
    print(key,value)
