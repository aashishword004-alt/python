
    
"""
# Write a program to create a Student class with name, age and display method.
5
class studen():
    def __init__(self,name,age,):
        self.name = name
        self.age = age 
    def displ(self):
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")
s1 = studen("Ashish",21)
s1.displ()

#Write a program to create a class Employee using a constructor.

class employee():
    def __init__(self):
        
 
# Write a program to demonstrate single inheritance.
class father():
    def display(self):
        print("this is from Father")
        
class child(father):
    def display(self):
        super().display()
        print("This is for child")
        
c1 = child()
c1.display()        

# Write a program to demonstrate multiple inheritance.
 
class father():
    def display(self):
        print("Father")

class mother():
   def display(self):
     print("mother")

class child(mother,father):
    def display(self):
        father().display()
        mother().display()
        print("child")
        
c1 = child()
c1.display()

# Write a program to demonstrate method overriding

class dog:
   def make_sound(self):
       return "WOW"

class cat:
    def make_sound(self):
        return "MMM"
    
def sound(obj):
    print(obj.make_sound())
    
sound(cat())

Write a program to demonstrate encapsulation.
"""
# Write a program to create a BankAccount class with deposit and withdraw methods.

class BankAccount():
    def __init__(self,bal):
        self.bal = bal
        
    def deposit(self,amount):
        balance = self.bal + amount
        self.bal = balance
        print(self.bal)
    def withdraw(self,amount):
        if amount > self.bal:
            print("Invalid balance")
        else:
            new_bal = amount - self.bal
            print(new_bal)
        
bk = BankAccount(800)
bk.withdraw(800)








