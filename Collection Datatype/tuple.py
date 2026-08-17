t1 =(56,88,44)

t2 =("hi", "hello","fly")
t3 = t1+t2
t4 = (99,)
t3 = t3+t4

print(t3)
print(t2)
tu2 =("hi", "hello","fly",12)
v1,v2,v3,v4 = tu2
print(v3)
stud =(("rachana",37),("rani",34))
print(stud[1][0])
#How to make changes in a tuple - convert to list
tup =("apple", "banana", "cherry")
print(type(tup))
tup=list(tup)
print(type(tup))
tup.append("grape")
tup = tuple(tup)
print(tup)
print(tup.count("cherry"))
print(tup.index("cherry"))
