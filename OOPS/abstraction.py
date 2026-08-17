"""Abstraction is the OOP property that hides the internal implementation
details of the program and exposes only what is needed.
Example: using an ATM card, driving a vehicle, working of a remote.

In Python there are 2 types of classes: Concrete & Abstract

Concrete Class  -> can be instantiated (objects can be created from it)
Abstract Class  -> cannot be instantiated, as long as it still has at
                   least one unimplemented abstract method

Abstract classes are built using the abc module:
    abc            -> the module
    ABC            -> the class you inherit from
    @abstractmethod -> the decorator that marks a method as mandatory

An abstract class declares the methods that MUST be overridden
(implemented) inside its child classes. If a child skips one, that child
also becomes abstract and cannot be instantiated either.

A decorator: a callable that takes a function and returns a modified
version of it, adding behaviour without editing the original function's
source code.
"""
from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id
        pass
    @abstractmethod #@symbol make the abstractmethod a decorator
    def calculate_salary(self): #now salary is an abstract method
        pass
    @abstractmethod
    def bonues_calculation(self ):
        pass


    def get_basic_info(self):
        return f"Employee : {self.name} , ID : {self.emp_id}"

class fullTime_Employee(Employee):
    def __init__(self,name,emp_id,salary):
        super().__init__(name,emp_id)
        self.salary = salary
    def calculate_salary(self):
       return (f"The full salary is:{self.salary}")
    def bonues_calculation(self):
        bonus = self.salary * 0.20
        print(f"The Bonues salary is:{bonus}")

class partTime_Employee(Employee):
    def __init__(self,name,emp_id,hourly_wage,hours_worked):
        super().__init__(name,emp_id)
        self.hourly_wage = hourly_wage
        self.hours_worked = hours_worked
    def calculate_salary(self):
        total_salary = self.hourly_wage * self.hours_worked
        return (total_salary)
    def bonues_calculation(self,salary):
        self.salary = salary
        bonus = self.salary * 0.10
        print(f"The Bonues salary is:{bonus}")


full_emp1 = fullTime_Employee("Rachana",1,100)
print(full_emp1.calculate_salary())
print(full_emp1.get_basic_info())
part_emp1 = partTime_Employee("Rachana",12,100,40)
print(part_emp1.calculate_salary())
print(part_emp1.get_basic_info())
full_emp1.bonues_calculation()
part_emp1.bonues_calculation(50000)