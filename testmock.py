# 1.qn
class vehicle:
        pass
r1=vehicle()
print(r1)

#2.qn
class vehicle:
    pass
class bus(vehicle):
    pass
b1 = Bus()
print((b1.Vehicle))

# 3.qn
class Vehicle:
    color = "yellow"

class Bus(Vehicle):
    pass


s1=vehicle()
print(s1.color)
a1=bus()
print(a1.color)

#qn7
from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return "Bark"

class Cat(Animal):
    def speak(self):
        return "Meow"

d = Dog()
c = Cat()
print(d.speak()) 
print(c.speak())

#qn.5
class Bank:
          currency = "USD"

class SavingsAccount(Bank):
    currency = "EUR" 

class CheckingAccount(Bank):
    currency = "INR"  

print(Bank.currency)           
print(SavingsAccount.currency) 
print(CheckingAccount.currency)     

#qn.4
class Person:
    country = "USA"

class Student(Person):
    pass

class Employee(Person):
    pass

s = Student()
e = Employee()
print(s.country)  
print(e.country)


