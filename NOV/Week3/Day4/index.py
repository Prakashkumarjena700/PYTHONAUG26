# Encapsulation
# Inheritance
# Polymorphism
# Abstraction

# Encapsulation
# Everything wrap inside the class data, attribute, methods,construtor
class BankAccount:
    bankName = "SBI"
    
    def __init__(self, name,amount=0):
        self.name = name
        self.amount = amount
    
    def deposit(self,amount):
        self.amount += amount

u1 = BankAccount("Soumya",1000)            

# Inheritance
# it allows one class to acquire attrubute and methods on another class 
# Single Inheritance  (1 Parent, 1 Child)
class Vehicle:                         # Parent Class
    color = "White"
    def start(self):
        print("Vehicle started")
        
    def stop(self):
        print("Vehicle stopped")   
        
class Bus(Vehicle):                   # Child Clss

    def drive(self):
        print("Bus is moving")
             
b1 = Bus()
# b1.start()             
# print(b1.color)

# Multiple Inheritance  (Multiple Parent , one Child)   
class Camera:                           # Parent Class
    def take_pic(self):
        print("Taking Photos")
        
class GPS:                              # Parent Class
    def tracking_location(self):
        print("Location is tracking")  

class SmartDevices(Camera, GPS):       # Child Classs
    def connect(self):
        print("Devices connectd") 
        
sd = SmartDevices()
# sd.take_pic()
# sd.tracking_location()
# sd.connect()
                     
                     
# Multilavel Inheritance (1 Parent -> Child 1 -> Child 2 -> child 3 ....)
class Vehicle:                            # Parent Class
    def start(self):
        print("Vehicle Started")
    
class Car(Vehicle):                       # 1st Child Clss
    def drive(self):
        print("Car is moving")        

class EletricCar(Car):                    # 2nd Child Clss
    def charge(self):
        print("Car is charging...")    
         

c1= Car()
c1.charge()               

# Hierarchical Inheriance (1 parent, multiple child)
class Animal:             # Parent Class
    def eat(self):
        pass
    
class Dog(Animal):         # Child 
    def lages(self):
        print("4 lages")

class Cat(Animal):        # Child 
    def sound(self):
        pass           

class Cow(Animal):        # Child 
    def sound(self):
        pass           

class Goat(Animal):        # Child 
    def sound(self):
        pass           
    

# Hybrid Inheritance  (combination of 2 or more...)
class Vehicle:
    def start(self):
        print("Vehicle start")
        

class Car(Vehicle):
    def drive(self):
        print("Car is moving")


class Bike(Vehicle):
    def ride(self):
        print("Bike is riding")      
        
class HybridCar(Car, Bike):
    def hyFunc(self):
        print("Hybrid car with both car and bike functionalities...")                  
        
        
# Polymorphism 
# Same methods but different functionality
class Cow:
    def sound(self):
        print("Cow moo")        

class Cat:
    def sound(self):
        print("Cat meow")  
        
class Dog:
    def sound(self):
        print("Dog barks")        
                
                
# Abstraction 
# Hiding something      
from abc import ABC,abstractmethod
          
class Vehicle():
    color = "red"
    
    @abstractmethod
    def start(self):
        # Common functionality that every child must implement
        pass
    
    def end(self):
        print("Vehicle stop")
   
   
class Car(Vehicle):
    def start(self):
        # common + own 
        print("Car starting....")    


class EletricalCar(Vehicle):
    def start(self):
        # common + own 
        print("Eletrical vehicle star...")        