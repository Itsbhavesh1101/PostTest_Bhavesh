#Q1
class BankAccount:
    def __init__(self):
        self.balance = 10000
        
    def deposit(self, amount):
        self.balance += amount
        print(f"Balance:", self.balance)
        
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient")
        else:
            self.balance -= amount
            print(f"Balance:", self.balance)
            
    def get_balance(self):
        print("Current Balance:", self.balance)
        
        
a1 = BankAccount()
a1.deposit(5000)
a1.get_balance()
a2 = BankAccount()
a2.withdraw(2000)
a2.get_balance()



#Q2
class Person:
    def walk(self):
        print("I can walk")
        
    def talk(self):
        print("I can talk")
        
class Teacher(Person):
    def teach(self):
        print("I can teach")
        
class Student(Person):
    def study(self):
        print("I can study")
        
a1 = Teacher()
a1.walk()
a1.talk()
a1.teach()

a2 = Student()
a2.walk()
a2.talk()
a2.study()


#Q3
from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass
    
    @abstractmethod
    def receipt(self):
        pass
    
class Gpay(Payment):
    def pay(self):
        print("Payment through Gpay")
        
    def receipt(self):
        print("Receipt generated for Gpay payment")
        
class CreditCard(Payment):
    def pay(self):
        print("Payment through Credit Card")
        
    def receipt(self):
        print("Receipt generated for Credit Card payment")
        
g = Gpay()
g.pay()
g.receipt()

c = CreditCard()
c.pay()
c.receipt()