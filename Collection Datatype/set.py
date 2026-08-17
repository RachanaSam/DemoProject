from typing import FrozenSet

s1 = set()
s2={55}
print(type(s1))
print(type(s2))
s4={9,True,"kio",77,56.4,True}
print(s4)
#convert a list into set
l=[9,True,"kio",77,56.4,True]
l=set(l)
print(l)
s4.add(23)#single value add
print(s4)
s4.update(['apple','banana'])#add more than one value to set
print(s4)
s4.remove(77)
print(s4)

s4.discard("java")#if this element is present discrd remove this element else no error
print(s4)
s4.pop()#remove any element
print(s4)
s10 = {1,2,3,4,5,6}
s11 ={5,6,7,8,9,10}
print(s11.union(s10))
print(s10.intersection(s11))
print(s10.difference(s11))
print(s10.symmetric_difference(s11))
s12 = {1,2}
print(s12.issubset(s10))
print(s10.issuperset(s12))
print(s10.isdisjoint(s12))

#Frozen set - immutable version of a set
s13 =frozenset ([1,2,3,4])
print(s13)
s13.add(5)
print(s13)

