from abc import ABC, abstractclassmethod, abstractmethod

# EASY — Exercises 1–5

# 1. Create an abstract class Animal with an abstract method sound(). Implement it in Dog.

# class Animal(ABC):
#     @abstractmethod
#     def sound(self):
#         pass

# class Dog(Animal):
#     def sound(self):
#         print("Dog barks")

# dog = Dog()
# dog.sound()

# 2. Create an abstract class Vehicle with an abstract method start(). Implement it in Car.

# class Vehicle(ABC):
#     @abstractclassmethod
#     def start(self):
#         pass

# class Car(Vehicle):
#     def start(self):
#         print("Car engine started")

# car = Car()
# car.start()

# 3. Create an abstract class Shape with an abstract method area(). Implement it in Rectangle.

# class Shape(ABC):
#     @abstractclassmethod
#     def method(self):
#         pass

# class Rectangle(Shape):
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width
#     def area(self):
#         return self.length * self.width

# rectangle = Rectangle(25, 25)
# print("Area :", rectangle.area())
    
# 4. Create an abstract class Person with an abstract method display(). Implement it in Student.

# class Person(ABC):
#     @abstractclassmethod
#     def display(self):
#         pass

# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def display(self):
#         print("Name :", self.name)
#         print("Age :", self.age)

# student = Student("Maulik", 25)
# student.display()

# 5. Create an abstract class Bank with an abstract method interest_rate(). Implement it in SBI.

# class Bank(ABC):
#     @abstractclassmethod
#     def interest_rate(self):
#         pass

# class SBI(Bank):
#     def interest_rate(self):
#         return 7.5

# sbi = SBI()
# print("SBI Interest Rate:", sbi.interest_rate(), "%")

# MEDIUM — Exercises 6–10

# 6. Create an abstract class Payment with an abstract method pay(). Implement it in UPI and CreditCard.

# class Payment(ABC):
#     @abstractclassmethod
#     def pay(self, amount):
#         pass

# class UPI(Payment):
#     def pay(self, amount):
#         print("Paid", amount, "Using UPI")

# class CreaditCard(Payment):
#     def pay(self, amount):
#         print("Paid", amount, "Using CreditCard")

# upi = UPI()
# creaditcard = CreaditCard()
# upi.pay(4500)
# creaditcard.pay(45000)

# 7. Create an abstract class Employee with abstract methods calculate_salary() and display_details().

# class Employee(ABC):
#     abstractclassmethod
#     def calculate_salary(self):
#         pass
#     abstractclassmethod
#     def display_details(self):
#         pass

# class FUllTimeEmployee(Employee):
#     def __init__(self, name, monthly_salary):
#         self.name = name
#         self.monthly_salary = monthly_salary

#     def calculate_salary(self):
#         return self.monthly_salary
#     def display_details(self):
#         print("Employee:", self.name)
#         print("Salary:", self.calculate_salary())

# employee = FUllTimeEmployee("Amit", 45000)
# employee.display_details()

# 8. Create an abstract class Appliance with an abstract method turn_on(). Implement it in Fan, TV, and AC.

# class Appliance(ABC):
#     @abstractmethod
#     def turn_on(self):
#         pass
# class Fan(Appliance):
#     def turn_on(self):
#         print("Fan is running")
# class TV(Appliance):
#     def turn_on(self):
#         print("TV is turned on")
# class AC(Appliance):
#     def turn_on(self):
#         print("AC is cooling the room")

# fan = Fan()
# tv = TV()
# ac = AC()

# fan.turn_on()
# tv.turn_on()
# ac.turn_on()

# 9. Create an abstract class Notification with a method send(). Implement it in EmailNotification and SMSNotification.

# class Notification(ABC):
#     @abstractclassmethod
#     def send(self, message):
#         pass

# class EmailNotification(Notification):
#     def send(self, message):
#         print("Email sent :", message)

# class SMSNotification(Notification):
#     def send(self, message):
#         print("SMS sent :", message)

# email = EmailNotification()
# sms = SMSNotification()
# email.send("Welcom to our website")
# sms.send("Hello how are you")

# 10. Create an abstract class Database with abstract methods connect() and disconnect(). Implement them in MySQL and PostgreSQL.

# class Database(ABC):
#     @abstractclassmethod
#     def connect(self):
#         pass
#     @abstractclassmethod
#     def disconnect(self):
#         pass

# class MySOL(Database):
#     def connect(self):
#         print("Connected to MySQL")
#     def disconnect(self):
#         print("Disconnected to from MySQL")

# class PostgreSQL(Database):
#     def connect(self):
#         print("Connected to PostgreSQL")
#     def disconnect(self):
#         print("Disconnected to from PostgreSQL")

# mysql = MySOL()
# postgres = PostgreSQL()

# mysql.connect()
# mysql.disconnect()

# postgres.connect()
# postgres.disconnect()

# ADVANCED — Exercises 11–15

# 11. Create an abstract class Account with abstract methods deposit() and withdraw(). Implement it in SavingAccount and CurrentAccount.

# class Account(ABC):
#     @abstractclassmethod
#     def deposit(self):
#         pass
#     @abstractclassmethod
#     def withdraw(self):
#         pass

# class SavingAccount(Account):
#     def __init__(self, balance):
#         self.balance = balance

#     def deposit(self, amount):
#         if amount > 0:
#             self.balance += amount
#             print("Savings deposit successful.")

#     def withdraw(self, amount):
#         if 0 < amount <= self.balance:
#             self.balance -= amount
#             print("Saving withdrawal succeddful")
#         else:
#             print("Insufficient balance")

# class CurrentAccount(Account):
#     def __init__(self, balance):
#         self.balance = balance

#     def deposit(self, amount):
#         if amount > 0:
#             self.balance += amount
#             print("Savings deposit successful.")

#     def withdraw(self, amount):
#         if 0 < amount <= self.balance:
#             self.balance -= amount
#             print("Saving withdrawal succeddful")
#         else:
#             print("Insufficient balance")

# Saving = SavingAccount(45000)
# Current = CurrentAccount(85000)

# Saving.deposit(50000)
# Current.deposit(65000)

# Saving.withdraw(45000)
# Current.withdraw(65000)

# print("Saving Balance:", Saving.balance)
# print("Current Balance:", Current.balance)

# 12. Create an abstract class Course with abstract methods enroll() and calculate_fees(). Implement it in different course types.

# class Course(ABC):
#     @abstractclassmethod
#     def enroll(self):
#         pass
#     @abstractclassmethod
#     def calculate_fees(self):
#         pass

# class PythonCourse(Course):
#     def enroll(self, student_name):
#         print(student_name, "enrolled in python course.")
#     def calculate_fees(self):
#         return 5000

# class JavaCourse(Course):
#     def enroll(self, student_name):
#         print(student_name, "enrolled in Java course.")
#     def calculate_fees(self):
#         return 8000
            
# python = PythonCourse()
# java = JavaCourse()

# python.enroll("Rahul")
# print("Python Fees :", python.calculate_fees())

# java.enroll("Mahul")
# print("Java Fees :", java.calculate_fees())

# 13. Create an abstract class Vehicle with abstract methods start_engine(), stop_engine(), and fuel_type(). Implement it in multiple vehicles.

# class Vehicle(ABC):

#     @abstractmethod
#     def start_engine(self):
#         pass
#     @abstractmethod
#     def stop_engine(self):
#         pass
#     @abstractmethod
#     def fuel_type(self):
#         pass

# class Car(Vehicle):

#     def start_engine(self):
#         print("Car engine started")
#     def stop_engine(self):
#         print("Car engine stopped")
#     def fuel_type(self):
#         print("Petrol")

# class ElectricCar(Vehicle):

#     def start_engine(self):
#         print("Electric motor started")
#     def stop_engine(self):
#         print("Electric motor stopped")
#     def fuel_type(self):
#         print("Electricity")

# class Bike(Vehicle):

#     def start_engine(self):
#         print("Bike engine started")
#     def stop_engine(self):
#         print("Bike engine stopped")
#     def fuel_type(self):
#         print("Petrol")

# vehicles = [Car(), ElectricCar(), Bike()]

# for vehicle in vehicles:
#     vehicle.start_engine()
#     vehicle.fuel_type()
#     vehicle.stop_engine()
#     print()


# 14. Create an abstract class FoodDelivery with abstract methods place_order() and calculate_bill(). Implement it for two delivery services.

# class FoodDelivery(ABC):

#     @abstractmethod
#     def place_order(self, food):
#         pass

#     @abstractmethod
#     def calculate_bill(self, price):
#         pass

# class Zomato(FoodDelivery):

#     def place_order(self, food):
#         print("Order placed through Zomato:", food)
#     def calculate_bill(self, price):
#         delivery_charge = 30
#         return price + delivery_charge

# class Swiggy(FoodDelivery):

#     def place_order(self, food):
#         print("Order placed through Swiggy:", food)
#     def calculate_bill(self, price):
#         delivery_charge = 40
#         return price + delivery_charge

# zomato = Zomato()
# swiggy = Swiggy()

# zomato.place_order("Pizza")
# print("Zomato Bill:", zomato.calculate_bill(200))
# swiggy.place_order("Burger")
# print("Swiggy Bill:", swiggy.calculate_bill(150))

# 15. Build a complete employee management system using abstract classes, inheritance, and polymorphism.

# class Employee(ABC):
#     def __init__(self, emp_id, name):
#         self.emp_id = emp_id
#         self.name = name

#     @abstractclassmethod
#     def calculate_salary(self):
#         pass
#     @abstractclassmethod
#     def display_details(self):
#         pass

# class FullTimeEmployee(Employee):
#     def __init__(self, emp_id, name, monthly_salary):
#         super().__init__(emp_id, name)
#         self.monthly_salary = monthly_salary

#     def calculate_salary(self):
#         return self.monthly_salary

#     def display_details(self):
#         print("Employee ID:", self.emp_id)
#         print("Name:", self.name)
#         print("Type: Full Time")
#         print("Salary:", self.calculate_salary())

# class PartTimeEmployee(Employee):
#     def __init__(self, emp_id, name, hours, hourly_rate):
#         super().__init__(emp_id, name)
#         self.hours = hours
#         self.hourly_rate = hourly_rate

#     def calculate_salary(self):
#         return self.hours * self.hourly_rate

#     def display_details(self):
#         print("Employee ID:", self.emp_id)
#         print("Name:", self.name)
#         print("Type: Part Time")
#         print("Salary:", self.calculate_salary())

# class ContractEmployee(Employee):
#     def __init__(self, emp_id, name, contract_amount):
#         super().__init__(emp_id, name)
#         self.contract_amount = contract_amount

#     def calculate_salary(self):
#         return self.contract_amount

#     def display_details(self):
#         print("Employee ID:", self.emp_id)
#         print("Name:", self.name)
#         print("Type: Contract")
#         print("Salary:", self.calculate_salary())       

# class EmployeeManagement:
#     def __init__(self):
#         self.employees = []

#     def add_employee(self, employee):
#         self.employees.append(employee)
#         print("Employee added successfully")

#     def display_all_employees(self):
#         print("\nEMPLOYEE MANAGEMENT SYSTEM")
#         print("-----------------------------------")

#         for employee in self.employees:
#             employee.display_details()
#             print("-----------------------------------")
    
#     def calculate_total_salary(self):
#         total = 0

#         for employee in self.employees:
#             total += employee.calculate_salary()

#         print("Total Salary:", total)

# # Creating Employee Objects
# emp1 = FullTimeEmployee(101, "Rahul", 50000)
# emp2 = PartTimeEmployee(102, "Amit", 80, 500)
# emp3 = ContractEmployee(103, "Priya", 40000)

# # Creating Management System
# management = EmployeeManagement()

# # Adding Employees
# management.add_employee(emp1)
# management.add_employee(emp2)
# management.add_employee(emp3)

# # Displaying Employee Details
# management.display_all_employees()

# # Calculating Total Salary
# management.calculate_total_salary()