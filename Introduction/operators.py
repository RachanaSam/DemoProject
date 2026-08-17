#Arithematic operators
a,b=10,20
print(a+b)#sum
print (a-b)
print(a*b)
print(a/b)
print(a//b)#flor division - only return left side value of result
print(a%b)
print(a**2)
#comparison operator - always return true or flase
print(a>b)
print(a<b)
print(a==b)
print(a<=b)
print(a>=b)
print(a!=b)

#logical operators - AND, OR, NOT
print(a<b and a==b)
print(a>b or a!=b)
print(not a<b)
a+=b #a= a+b
a-=b
a*=b

#membership operator  - in , not in
name = "Rani"
print('s' in name)
li =[10,20,30]
print(60 not in li)
age = 85

#Identity operator - is or is not
name = "anu"
name1 ="ANU"
print(name1 is name)
print(name1 is not name)

"""a,b="hello","hi"
print(a+b)#concatination
a,b="hello",10
print(a+b)

#Excesice 1 - input base and exponent and solve the operation
base = int(input("Enter base value:"))
exposent = int(input("Enter exponent:"))
result = base ** exposent
print(result)
"""
