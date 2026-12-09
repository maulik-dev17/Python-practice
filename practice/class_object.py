# 1. Create a Student class with name and age.

# class student:
#     name = "Maulik"
#     age = 25
# s1 = student()
# print(s1.name, s1.age)

# 2. Create an object of a Car class.

# class car :
#     name = "Rolle-roces"
#     price = 25000000
# car1 = car()
# print(car1.name, car1.price)

# 3. Create a class with an addition method.

# class Addition:
#     def add(self, a, b):
#         return a + b
# obj = Addition()
# print(obj.add(10, 20))

# 4. Create an Employee class with name and salary.

# class Employee:
#     Name = "Maulik Prajapati"
#     Salary = 15000

# emp = Employee()
# print(emp.Name, emp.Salary)

# 5. Create a Rectangle class to calculate area.

# class Rectangle: 
#     def area(self, l, w):
#         return l * w

# r = Rectangle()
# print(r.area(10, 25))

# 6. Create a Circle class to calculate area.

# class Circle:
#     def area(self, r):
#         return 3.14 * r * r
# r = Circle()
# print(r.area(2))

# 7. Create a Student class with a display method.

# class StudentInfo:
#     def display(self):
#         print("Welcome Student")
# s = StudentInfo()
# s.display()

# 8. Create a BankAccount class with deposit functionality.

# class BankAccount: 
#     def __init__(self, balance):
#         self.balance = balance
#     def deposit(self, balance):
#         self.balance += balance
# account = BankAccount(11000)
# print(account.balance)
# account.deposit(5000)    
# print(account.balance)

# 9. Create a Laptop class with brand and price.

# class Laptop:
#     def __init__(self, brand, price):
#         self.brand = brand
#         self.price = price

# l = Laptop("HP", 50000)
# print(l.brand, l.price)

# 10. Create a Calculator class with addition, subtraction, multiplication, and division.

# class Calculator:
#     def add(self, a, b):
#         return a + b

#     def subtract(self, a, b):
#         return a - b

#     def multiply(self, a, b):
#         return a * b

#     def divide(self, a, b):
#         return a / b

# calc = Calculator()
# print(calc.add(10, 5))
# print(calc.subtract(10, 5))
# print(calc.multiply(10, 5))
# print(calc.divide(10, 5))

# 1. Create a class `Person` with a constructor that initializes `name` and `age`. Create an object and print both values.

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
# p1 = Person("Rahul", 23)

# print("Name :", p1.name)
# print("Age :", p1.age)

# 2. Create a class `Car` with attributes `brand` and `price`. Initialize them using a constructor and print details.

# class Car:
#     def __init__(self, brand, price):
#         self.brand = brand
#         self.price = price
# c1 = Car("Toyota", 230000)

# print("Brand :",c1.brand)
# print("Price :", c1.price)

# 3. Create a class `Student` that takes `name`, `roll_no`, and `marks` in the constructor. Print student info.

# class Student:
#     def __init__(self, name, roll_on, marks):
#         self.name = name
#         self.roll_on = roll_on
#         self.marks = marks
# s1 = Student("Maulik", 25, 95)

# print("Name :", s1.name)
# print("Roll Number :", s1.roll_on)
# print("Marks :", s1.marks)

# 4. Create a class `Laptop` with constructor parameters `brand` and `ram`. Create 3 objects with different values.

# class Laptop:
#     def __init__(self, brand, ram):
#         self.brand = brand
#         self.ram = ram
# l1 = Laptop("HP Palivion", "8GB")
# l2 = Laptop("Macbooks", "56GB")
# l3 = Laptop("Assus", "12GB")

# print("Laptop:" ,l1.brand, l1.ram)
# print("Laptop:" ,l2.brand, l2.ram)
# print("Laptop:" ,l3.brand, l3.ram)

# 5. Create a class `Book` with `title` and `author`. Print them after object creation.

# class Book:
#     def __init__(self, title, author):
#         self.title = title
#         self.author = author
# b1 = Book("Psychology of Success", "Nepoliun hill")

# print("Book :", b1.title)        
# print("Author :", b1.author)        

# 6. Create a class `Rectangle` with constructor taking `length` and `width`. Print both values.

# class Rectangle:
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width
# r1 = Rectangle(10, 5)

# print("Length:", r1.length)
# print("Width:", r1.width)

# 7. Create a class `Employee` with `name`, `salary`, and `department`. Create multiple objects and print details.

# class Employee:
#     def __init__(self, name, salary, department):
#         self.name = name
#         self.salary = salary
#         self.department = department
# e1 = Employee("Rahul", 30000, "IT")
# e2 = Employee("Priya", 40000, "HR")
# e3 = Employee("Amit", 35000, "Finance")

# print(e1.name, e1.salary, e1.department)
# print(e2.name, e2.salary, e2.department)
# print(e3.name, e3.salary, e3.department)
        
# 8. Create a class `Mobile` with `brand`, `model`, and `price`. Initialize using constructor and print all attributes.

# class Mobile:
#     def __init__(self, brand, model, price):
#         self.brand = brand
#         self.model = model
#         self.price = price

# m1 = Mobile("Samsung", "S24", 75000)

# print("Brand:", m1.brand)
# print("Model:", m1.model)
# print("Price:", m1.price)

# 9. Create a class `BankAccount` with `account_holder` and `balance`. Initialize balance using constructor.

# class BankAccount:
#     def __init__(self, account_holder, balance):
#         self.account_holder = account_holder
#         self.balance = balance
# a1 = BankAccount("Maulik", 25000000)

# print("Account Holder:", a1.account_holder)
# print("Balance:", a1.balance)

# 10. Create a class `Movie` with `title`, `rating`, and `year`. Create objects and print their details.

# class Movie:
#     def __init__(self, title, rating, year):
#         self.title = title
#         self.rating = rating
#         self.year = year

# m1 = Movie("3 Idiots", 9.0, 2009)
# m2 = Movie("Dangal", 8.3, 2016)
# m3 = Movie("Pathaan", 6.0, 2023)

# print("Movie :", m1.title, "Rating :", m1.rating, "Year :", m1.year)
# print("Movie :", m2.title, "Rating :", m2.rating, "Year :", m2.year)
# print("Movie :", m3.title, "Rating :", m3.rating, "Year :", m3.year)