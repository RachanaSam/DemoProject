"""
class VehicleClass:
    #attribute of a class
    colur = "black"
    #methods of a class
    def seating_capacity(self,no_of_seat): #self - current instance(object) of the class
        self.no_of_seat=no_of_seat
        print("2")
        print(no_of_seat)
    def insur(self,v):#self should be the first parameter of every method
        print("available")
        print(v)
        print(self.no_of_seat)

car = VehicleClass()
bus = VehicleClass()
print(car.colur)
print(bus.colur)
car.seating_capacity(4)
car.insur(100)
#bus.insur(1000)
#bus.seating_capacity(8)
car.is_test = True
print(car.is_test)
#if we want to use a variable or attribute everywhere inside the class we should convert the variable to an instance variable
#if we want to use this instance variable inside another method then both methods should be invoked using same object
"""
class Student:

  def total_mark(self,a,b,c):
      self.a=a
      self.b=b
      self.c=c
      totalmark=a+b+c
      return totalmark
  def avg_mark(self):
      avgmark=(self.a+self.b+self.c)/3
      return avgmark
  def mark_percentage(self):
      markPercentage=(self.a+self.b+self.c)/100
      return markPercentage
s1 = Student()
s2 = Student()
s3 = Student()
s1_totalmark = s1.total_mark(30,40,50)
print(s1_totalmark)
print(s1.avg_mark())
print(s1.mark_percentage())
s2_totalmark = s2.total_mark(10,20,30)
print(s2_totalmark)
print(s2.avg_mark())
print(s2.mark_percentage())
s3_totalmark = s3.total_mark(10,20,10)
print(s3_totalmark)
print(s3.avg_mark())
print(s3.mark_percentage())
