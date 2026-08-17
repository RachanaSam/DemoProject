"""
ERRORS vs EXCEPTIONS

The real distinction is WHEN the problem occurs, not the name.

COMPILE-TIME (parse-time) -- cannot be handled with try/except:
    Python parses the whole file before executing any of it.
    If parsing fails, nothing runs at all.
        SyntaxError       - invalid Python grammar
        IndentationError  - subclass of SyntaxError; inconsistent indenting
        TabError          - mixing tabs and spaces

RUNTIME -- CAN be handled with try/except:
    The file parsed fine and is executing; something goes wrong mid-run.
        ValueError         - right type, wrong value      int("abc")
        TypeError          - wrong type entirely          "5" + 5
        ZeroDivisionError  - division by zero             10 / 0
        NameError          - variable not defined         print(x)
        AttributeError     - object has no such attribute
        KeyError           - dictionary key not found
        IndexError         - list index out of range
        FileNotFoundError  - file does not exist

NOTE: the "-Error" suffix is only a naming convention. Almost every one
of these inherits from the Exception class, including SyntaxError.

#keywords used for exception - try, expect, else & finally

Exception handle is a mechanism used to handle runtime error so that program doesnot doesnot crash unexpectly
try block help us to cathch error and expect allow as to respond to errors properly
finally help us to continue code excution
else block is used to conform and continue error free code execution and always followed by try block
try --> except --> finally
try --> else --> finally(if error occur)


create a class named calculator
create 4 methods - add,sub,mul & div
input 2 number for each method
welcome, which operation to chose, input 2 numbers,  display result
"""
try:
    age = int(input("your age"))
    print(age>=18)
except ValueError:
    print("please enter a valid input")
else:
    if(age>=18):
        print("your old enough to vote",age)
    else:
        print("your not old enough to vote")

finally:
    print("Thankyou")