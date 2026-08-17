"""To store multiple datatype in single variable
List, Tuple,set,Dictionary
List>Features>Mutable,orderer,Duplication allowed,Multidata,iterable """
l1 = [5,"tiger",54.56,True,5.,"you"]
#The above method is delcration and initalization
print(type(l1))
print(l1)
#to apply declartion only
l2=list()
print(type(l2))
l2 = []
#Indexing
print(l1[3])
#list length
print(len(l1))
#To slice a part of list
print(l1[3:6])
#Negative indexing
print(l1[-2])