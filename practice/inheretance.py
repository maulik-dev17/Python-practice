# Create a Parent class and Child class.

# class Parent:
#     def __init__(self, name):
#         self.name = name

#     def show_name(self):
#         print("Name : ", self.name)
# class Child(Parent): 
#     def __init__(self, name, age):
#         super().__init__(name)
#         self.age = age

#     def show_age(self):
#         print("Age : ", self.age)

# child = Child("Maulik", 23)
# child.show_name()
# child.show_age()

# Create a Person class and Student class.

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def show_person(self):
#         print("Name:", self.name)
#         print("Age:", self.age)


# class Student(Person):
#     def __init__(self, name, age, course):
#         super().__init__(name, age)
#         self.course = course

#     def show_student(self):
#         self.show_person()
#         print("Course:", self.course)


# student = Student("Maulik", 22, "Python")

# student.show_student()

# Create an Animal class and Dog class.

# class Animal:
#     def __init__(self, name):
#         self.name = name
#     def eat(self):
#         print(self.name,"is eating")
# class Dog(Animal):
#     def bark(self):
#         print(self.name, "is barking")

# dog = Dog("Tommy")

# dog.eat()
# dog.bark()

# Create a Vehicle class and Bike class.

# class Vehicle:
#     def __init__(self, brand):
#         self.brand = brand
#     def start(self):
#         print(self.brand, "vehical is starting")

# class Bike(Vehicle):
#     def ride(self):
#         print(self.brand, "bike is riding")

# bike = Bike("Honda")

# bike.start()
# bike.ride()

# Demonstrate single inheritance.

# class Father:
#     def father_property(self):
#         print("Father owns a house")

# class Son(Father):
#     def son_property(self):
#         print("Son owns a bike")

# son = Son()

# son.father_property()
# son.son_property()

# Demonstrate multilevel inheritance.

# class Grandfather:
#     def grandfather_method(self):
#         print("I am Grandfather")

# class Father(Grandfather):
#     def father_method(self):
#         print("I am Father")

# class Son(Father):
#     def son_method(self):
#         print("I am Son")

# son = Son()

# son.grandfather_method()
# son.father_method()
# son.son_method()

# Demonstrate multiple inheritance.

# class Father:
#     def father(self):
#         print("Father class")
# class Mother:
#     def mother(self):
#         print("Mother class")
# class Son(Father, Mother):
#     pass

# c = Son()
# c.father()
# c.mother()

# Demonstrate hierarchical inheritance.

# class Animal:
#     def eat(self):
#         print("Eating")
# class Dog(Animal):
#     def eat(self):
#        print("Dog is eating")
# class Cat(Animal):
#     def eat(self):
#        print("Cat is eating")

# d = Dog()
# c = Cat()
# d.eat()
# c.eat()

# Use the super() function.

# class Parent:
#     def __init__(self):
#         print("Parent constructor")

# class Child(Parent):
#     def __init__(self):
#         super().__init__()
#         print("Child constructor")
# c = Child()

# Create an Employee class and Manager class.

# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
# class Manager(Employee):
#     def display(self):
#         print(self.name, self.salary)
        
# m = Manager("Amit", 50000)
# m.display()

# 1. Define a class Animal with attributes name and sound. Derive a class Dog from Animal with an additional attribute breed. Create instances of Dog and demonstrate inheritance.
# class Animal:
#     def __init__(self, name, sound):
#         self.name = name
#         self.sound = sound
# class Dog(Animal):
#     def behaviour(self):
#         print(self.name, self.sound)

# d = Dog("lucky", "Bhow Bhow Bhow")        
# d.behaviour()

# or chat version

# class Animal:
#     def __init__(self, name, sound):
#         self.name = name
#         self.sound = sound
# class Dog(Animal):
#     def __init__(self, name, sound, breed):
#         super().__init__(name, sound)
#         self.breed = breed
        
#     def behaviour(self):
#         print(self.name, self.sound , self.breed)
# d = Dog("Lucky", "Bhow Bhow Bhow", "Labrador")
# d.behaviour()

# 2. Create a class Shape with a method calculate_area. Derive classes Rectangle and Circle from Shape and override calculate_area in each subclass to compute the area specific to that shape.

# class Shape:
#     def calculate_area(self):
#         print("Calculating area of shape")

# class Rectangle(Shape):
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width
    
#     def calculate_area(self):
#         area = self.length * self.width
#         print("Area of Rectangle:", area)
        
# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius
        
#     def calculate_area(self):
#         area = 3.14 * self.radius * self.radius
#         print("Area of Circle:", area)

# r = Rectangle(10, 5)
# c = Circle(7)

# r.calculate_area()
# c.calculate_area()

# 3. Define a class Vehicle with attributes brand and year. Derive classes Car and Bike from Vehicle. Further derive classes SportsCar from Car and MountainBike from Bike. Show how attributes propagate through the inheritance chain.

# class Vehicle:
#     def __init__(self, brand, year):
#         self.brand = brand
#         self.year = year
    
#     def display(self):
#         print("Brand:", self.brand)
#         print("Year:", self.year)
        
# class Car(Vehicle):
#     def __init__(self, brand, year, fuel_type):
#         super().__init__(brand, year)
#         self.fuel_type = fuel_type
        
# class Bike(Vehicle):
#     def __init__(self, brand, year, bike_type):
#         super().__init__(brand, year)
#         self.bike_type = bike_type
    
# class SportsCar(Car):
#     def __init__(self, brand, year, fuel_type, speed):
#         super().__init__(brand, year, fuel_type)
#         self.speed = speed
        
#     def display(self):
#         super().display()
#         print("Fuel Type:", self.fuel_type)
#         print("Speed:", self.speed)
        
# class MountainBike(Bike):
#     def __init__(self, brand, year, bike_type, gear):
#         super().__init__(brand, year, bike_type)
#         self.gear = gear
    
#     def display(self):
#         super().display()
#         print("Bike Type:", self.bike_type)
#         print("Gears:", self.gear)
        
# s = SportsCar("BMW", 2025, "Petrol", "250 km/h")
# m = MountainBike("Hero", 2024, "Mountain", 21)

# print("Sports Car Details:")
# s.display()

# print("\nMountain Bike Details:")
# m.display()

# 4. Define a class Person with attributes name and age. Derive classes Student and Teacher from Person. Implement methods study() in Student and teach() in Teacher.

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def display(self):
#         print("Name:", self.name)
#         print("Age:", self.age)


# class Student(Person):
#     def study(self):
#         print(self.name, "is studying")


# class Teacher(Person):
#     def teach(self):
#         print(self.name, "is teaching")


# # Creating objects
# s = Student("Rahul", 20)
# t = Teacher("Amit", 35)

# print("Student Details:")
# s.display()
# s.study()

# print("\nTeacher Details:")
# t.display()
# t.teach()

# 5. Extend the previous example with Person by using super() to initialize attributes in subclasses Student and Teacher.

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def display(self):
#         print("Name:", self.name)
#         print("Age:", self.age)


# class Student(Person):
#     def __init__(self, name, age, course):
#         super().__init__(name, age)
#         self.course = course

#     def study(self):
#         print(self.name, "is studying", self.course)


# class Teacher(Person):
#     def __init__(self, name, age, subject):
#         super().__init__(name, age)
#         self.subject = subject

#     def teach(self):
#         print(self.name, "is teaching", self.subject)


# # Creating objects
# s = Student("Rahul", 20, "Python")
# t = Teacher("Amit", 35, "Java")

# print("Student Details:")
# s.display()
# print("Course:", s.course)
# s.study()

# print("\nTeacher Details:")
# t.display()
# print("Subject:", t.subject)
# t.teach()

# 6. Create classes A, B, and C. Class A has method display_A(), class B has method display_B(), and class C inherits from both A and B, implementing display_C() that calls both parent methods.

# class A :
#     def display_A(self):
#         print("This is class A")
# class B :
#     def display_B(self):
#         print("This is class B")
        
# class C(A,B):
#     def display_C(self):
#         self.display_A()        
#         self.display_B()
#         print("This is class C") 
        
# obj = C()
# obj.display_C()       

# 7. Illustrate the diamond problem in multiple inheritance and explain how method resolution order resolves it using a practical example.

# class A:
#     def show(self):
#         print("This is class A")
# class B(A):
#     def show(self):
#         print("This is class B")
# class C(A):
#     def show(self):
#         print("This is class C")
# class D(B, C):
#     pass

# obj = D()
# obj.show()

# 8. Define an abstract class Shape with an abstract method calculate_area(). Derive concrete classes Rectangle and Circle implementing calculate_area().
# from abc import ABC, abstractclassmethod

# class Shape(ABC):
#     @abstractclassmethod
#     def calculate_area(self):
#         pass
    
# class Rectangle(Shape):
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width
    
#     def calculate_area(self):
#         area = self.length * self.width
#         print("Area of Rectangle:", area)
        
# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius
    
#     def calculate_area(self):
#         area = 3.14 * self.radius * self.radius
#         print("Area of Circle:", area)
        
# # Creating objects
# r = Rectangle(10, 5)
# c = Circle(7)

# r.calculate_area()
# c.calculate_area()

# 10. Implement polymorphism using inheritance by defining a base class Animal with a method make_sound() and deriving classes Dog, Cat, and Bird, each overriding make_sound() to produce their respective sounds.
# class Animal:
#     def make_sound(self):
#         print("Animal makes a sound")


# class Dog(Animal):
#     def make_sound(self):
#         print("Dog says: Woof Woof")


# class Cat(Animal):
#     def make_sound(self):
#         print("Cat says: Meow Meow")


# class Bird(Animal):
#     def make_sound(self):
#         print("Bird says: Tweet Tweet")


# # Creating objects
# d = Dog()
# c = Cat()
# b = Bird()

# # Calling methods
# d.make_sound()
# c.make_sound()
# b.make_sound()

# Project 

# Design a class BankAccount with the following:

# 🔹 Attributes:
# account_holder
# balance (initial balance should be given while creating object)
# transactions (store history of operations)

# 🔹 Methods:
# deposit(amount)
# Add amount to balance
# Reject if amount ≤ 0
# withdraw(amount)
# Deduct amount from balance
# ❌ Do NOT allow withdrawal if:
# amount ≤ 0
# balance is insufficient
# Maintain minimum balance ₹1000
# check_balance()
# Display current balance
# show_transactions()
# Show all deposits and withdrawals


# class BankAccount:
#     def __init__(self, account_holder, balance):
#         self.account_holder = account_holder
#         self.balance = balance
#         self.transactions = []

#     def deposit(self, amount):
#         if amount <= 0:
#             print("Invalid deposit amount!")
#         else:
#             self.balance += amount
#             self.transactions.append("Deposited: ₹" + str(amount))
#             print("Amount deposited successfully!")

#     def withdraw(self, amount):
#         if amount <= 0:
#             print("Invalid withdrawal amount!")
#         elif self.balance - amount < 1000:
#             print("Insufficient balance! Minimum balance of ₹1000 must be maintained.")
#         else:
#             self.balance -= amount
#             self.transactions.append("Withdrawn: ₹" + str(amount))
#             print("Amount withdrawn successfully!")

#     def check_balance(self):
#         print("Account Holder:", self.account_holder)
#         print("Current Balance: ₹", self.balance)

#     def show_transactions(self):
#         print("\nTransaction History:")

#         if len(self.transactions) == 0:
#             print("No transactions yet.")
#         else:
#             for transaction in self.transactions:
#                 print(transaction)


# # Creating object
# b1 = BankAccount("Rahul", 50000)

# b1.deposit(20000)
# b1.withdraw(15000)
# b1.withdraw(60000)
# b1.deposit(-5000)

# b1.check_balance()

# b1.show_transactions()