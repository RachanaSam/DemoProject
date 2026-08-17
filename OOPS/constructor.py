#constructor is a special method that is automatically called or invoked when an object is created
#prepuce is to initialize assign value to object attribute
#structure of a constructor
"""
def __init__(self):
    pass

class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        print("s1 object created")
    def personal_info(self):
        print(f"student is{self.name} age is {self.age}")
s1 = Student("Rachana",30)
print(f"name={s1.name}age= {s1.age}")#constructor is invoked
s1.personal_info()
"""
class BankOperations:
    def __init__(self,account,init_bal,depo_amt,with_bal):
        self.account = account
        self.init_bal = init_bal
        self.depo_amt = depo_amt
        self.with_bal = with_bal
    def deposit(self,account):
        if self.account == account :
            self.depo_amt = self.init_bal + self.depo_amt
            return self.depo_amt
    def withdraw(self):
        if self.init_bal >= self.with_bal:
            self.init_bal -= self.with_bal
            print(f"withdraw successfully{self.init_bal}")
        else:
            print(f"withdraw failed{self.init_bal}")
    def balance(self):
        return self.depo_amt + self.with_bal



c1 = BankOperations(23456,5000,2000,1000)
c1.deposit(23456)
c1.withdraw()
print(c1.balance())