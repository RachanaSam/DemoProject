"""
# to iterate first n natural numbers and get the even numbers in separate list
n = int(input("enter the limit"))
even =[]
odd =[]
for i in range(1,n+1):
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print(f'even{even}')
print(f'odd{odd}')

#find sum of first 10 natural number without using inbuilt function
sum=0
for i in range(10):
    sum+=i
print(sum)

#find the product of square of first 10 natural numbers
product = 1
for num in range(1,5):
    product*=num**2
print(product)

#count the number of items in a list without using len function
l1=[11,22,33,44]
count =0
for num in l1:
    count+=1
print(f'count is {count}')
"""
#find the count of different datatypes in a list
#integer,boolen,float,string,set,dict=1
#list,tuple=2
li = ["num",5,8.2,True,["hi",5],(8,"s"),["hi",5],(8,"s"),{"d":7,"t":9},{7,8,9}]
