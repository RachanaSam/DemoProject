"""
x=int(input("enter a number"))
if x>0:
    print("number is positive")

y=int(input("enter your age"))
if y>=18 :
    print(f"Eligiagble of voting {y}")

z=int(input("enter a number"))
if z%2==0:
    print("even number")
else:
    print("odd number")

#input password from user check wheater length of password is 8
pas = input("enter a password")
if len(pas)==8 :
    print("ok")

#check wheather string is upper case
name=input("Enter name")
if name.isupper()==True:
    print("ok")
#input 2 numbers
num1 =int(input("enter first number"))
num2 =int(input("enter second number"))
if num1>num2:
    print("num1 is largest")
else:
    print("num2 is largest")

#input age and return discount available
age =int(input("enter age"))
if age>=60:
    print("you are eligiable for discount")
else:
    print(f"you are not eligiable for discount because you are {age} years old")

#input a number check its positive nagative or zero
x=int(input("enter a number"))
if x>0:
    print("number is positive")
elif x==0:
    print("number is zero")
else:
    print(f"{x}number is negative")

stud_mark = int(input("enter mark"))
if stud_mark>32:
    print("passed")
elif stud_mark==32:
    print("just passed")
else:
    print("failed")

mark1 =int(input("enter mark1"))
mark2 =int(input("enter mark2"))
total_mark = mark1+mark2
if total_mark>170:
    print("A Grade")
elif total_mark>160 and total_mark<170:
    print("B Grade")
elif total_mark>150 and total_mark<160:
    print("C Grade")
else:
    print("Fail")

#input a day number and return the day literal
day = int(input("Enter the day number"))
if day==1:

#input 3 number and find the largest
num1 = int(input("enter first number"))
num2 = int(input("enter second number"))
num3 = int(input("enter third number"))
if num1>num2 and num1>num3:
    print("number 1 is largest")
elif num2>num3 and num2>num1:
    print("number 2 is largest")
else:
    print("number 3 is largest")


#input a string and findout the datatype of first char

user = input("enter username")
s= user[0]

if s.isdigit()==True:
    print("ok")
else:
    print("not a digit")

#intial widrawal
bal =2500

amt = int(input("enter withdrawal amount: "))
if amt>bal:
    print("insufficent balance")
else:

        new_bal = bal - amt
        print(f"withdraw is success and your new balance amunt is {new_bal}")


#simple calculator
num1 = int(input("Enter number1"))
num2 = int(input("Enter number2"))
operator=input("Enter operator: '+', '*' , '/' , '-': ")
if operator=='+':
    print(num1+num2)
elif operator=='-':
    print(num1-num2)
elif operator=='*':
    print(num1*num2)
elif operator=='/':
    if num2 == 0:
        print("cannot divided by 0")
    else:
        print(num1/num2)
else:
    print("invalid operator")
"""
#Ternary operator
Num = int(input("enter number"))
print("Positive number" if Num>0 else "Negative number")



