#jump statements
from math import factorial
from selectors import SelectSelector
"""
for i in range(1,11):
    if (i==5):
        break
    else:
    print(i)

for i in range(1,11):
    if(i==5):
        continue
    else:
        print(i)


for i in range(1,51):

    if i==48:
        break
    if i%3==0:
        continue
    else:
        print(i)

#get the multiplication table of any number till 10th value
num = int(input("enter number"))
limit = int(input("enter limit"))
for i in range(1,limit+1):
    mul = i*num
    print(f'{i}*{num}={mul}')

#factorial of a number
factorial =1
num = int(input("enter number"))
for i in range(1,num+1):
    factorial = factorial * i
    print(factorial)

# write a python program to count the number of digits in a user input number
# eg: 425 --output [3]
# 8765 - 4

num = int(input("enter a number: "))
string_num = str(num)
count =0
for i in string_num:
    count+=1
print(f"the number of digits in {num} is {count} ")

# method 2

num = int(input("enter a number: "))
string_num = str(num)
count=0
for i in range(len(string_num)):
    count+=1
print(count)


# while loop
num = 425
count =0
while num>0:
    count+=1
    num = num//10
    # num//=10
print(count)
# num =425, 42, 4,
# when ever the condition gets false: while loop stops/break immedietly


# while loop : Executes a block of code as long as a condition is True.
#to go reverse iteratio, condition based iteration

num=10
while num>0:
    print(num)
    num-=1
    
#program to print all numbers from 1 to 100 that are divisiable by both 3 and 5
for i in range(1,101):
    if i%3==0 and i%5==0 :
        print(i)

my_list = []
for i in range(5):
    item =input("enter number:")
    my_list.append(item)
print(my_list)

#print all even numbers from 1-20

num = 1
while num <= 10:
    if num % 2 == 0:
        print(num)
    num += 1

#find factorial of a number
number = int(input("enter number"))
count =1
fact =1
while count <= number:
    fact *= count
    count +=1
print(fact)

#find the sum of digits of a number
number=456
sum=0
while number>0:
    rem=number%10
    sum+=rem
    number=number//10
print(sum)

#check whether a number is prime or not
#smallest prim number is 2,3,5,7,11...
number = int(input("enter number"))
for i in range(2,number):
    if number%i==0:
        print("Number is not prime")
        break
else:
    print("Number is prime")
        

print(f"Number {number} is a prime number")

#input a number and find all the prime numbers inside the limit
#Eg: if user input is 20 output = [2,3,5,7,11,13,17,19]
#check whether a number is prime or not using while loop
number = int(input("enter number"))
count = 2
while count < number:
    if number % count == 0:
        print("Number is not prime")
        break
    count += 1
else:
    print("Number is prime")
  
#generate fibonacci
#0,1,1,2,3,5,8,13
a=0
b=1
count =1
limit = 7
while count <= limit:
    print(a)
    c=a+b
    a=b
    b=c
    count+=1
"""






