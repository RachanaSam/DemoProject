"""
g=["hello",55,63.45,19,55,False,["hi","hello"]]

print(g)
print(g[6])
#list method
g.append("apple") #add element to the end of list, only one argument allowed
print(g)
print(g.append("banana"))#this return none because
g.clear()
print(g)
l2 = g.copy()
print(l2)
g.insert(0,"banana")
print(g)
g.insert(1,"apple")
print(g)
g.pop()#delete last element in the list
print(g)
l1 = [10,20,30,40]
#syntax for slicing : starting index: ending index+1:step
print(l1[0:3])
print(l1[0:5:2])
print(l1[0:])
print(l1[:6])
print(l1[:])
print(l1[::-1])#Reverse of the list using slicing

l2=["hello",55,63.45,55,19,55,False,["hi","hello"]]
print(l2.count(55))
print(l2.index(55))
l3 =[50,67,99]
l2.extend(l3)
print(l2)#added content of l3 to l2 at the end
l2.remove(55)
print(l2)
l2.reverse()
print(l2)
l4 = [88,55,66,22,-8,-40]
l4.sort()#ascending order only in case of numbers
print(l4)
l4.sort(reverse=True)#decending order
print(l4)
l5 = ["apple","cat","d","APPLE","CAT","D"]
l5.sort()
print(l5)
l5.sort(reverse=True)
print(l5)
l6 = ["u",56,"e",22]# sort doesn't support int and string together
l6.sort()
print(l6)

#Excicies
li = [30,-4,25,19,0,200,1]
li.sort()
print(li)
print(li[-1])
print(li[0])
"""
#Builtin Methods
l6 = [30,-4,25,19,0,200,1]
print(sum(l6))
print(min(l6))
print(max(l6))

y="hello"
y=="Hello"
print(type(y))== str