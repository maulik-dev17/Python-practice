# EASY — Exercises 1–5

# 1. Create a parent class Animal with method sound(). Override it in Dog.

# class Animal:
#     def sound(self):
#         print("Animal makes a sound")

# class Dog(Animal):
#     def sound(self):
#         print("Dog barks")

# animal = Animal()
# dog = Dog()

# animal.sound()
# dog.sound()

# 2. Create a parent class Vehicle with method start(). Override it in Car.

# class Vehicle:
#     def start(self):
#         print("Vehicle is starting")

# class Car(Vehicle):
#     def start(self):
#         print("Car engine is starting")


# vehicle = Vehicle()
# car = Car()

# vehicle.start()
# car.start()

# 3. Create a parent class Person with method display(). Override it in Student.

# class Person:
#     def display(self):
#         print("I am a person")

# class Student(Person):
#     def display(self):
#         print("I am a student")

# person = Person()
# student = Student()

# person.display()
# student.display()

# 4. Create a parent class Shape with method area(). Override it in Circle.

# class Shape:
#     def area(self):
#         print("Calculating shape area")

# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius

#     def area(self):
#         result = 3.14 * self.radius ** 2
#         print("Circle Area:", result)

# shape = Shape()
# circle = Circle(5)

# shape.area()
# circle.area()

# 5. Create a parent class Employee with method salary(). Override it in Manager.

# class Employee:

#     def salary(self):
#         print("Employee salary: 20000")

# class Manager(Employee):

#     def salary(self):
#         print("Manager salary: 50000")

# employee = Employee()
# manager = Manager()

# employee.salary()
# manager.salary()


# MEDIUM — Exercises 6–10

# 6. Create a parent class Bank with method interest_rate(). Override it in SBI, HDFC, and ICICI.
# 7. Create a parent class Payment with method pay(). Override it in UPI, Cash, and Card.
# 8. Create a parent class Device with method power_on(). Override it in Laptop and Mobile. Use super().
# 9. Create a parent class Animal with method eat(). Override it in Dog and call the parent method using super().
# 10. Create a parent class Notification with method send_message(). Override it in Email and SMS.

# ADVANCED — Exercises 11–15

# 11. Create a parent class Employee with method calculate_salary(). Override it in Developer, Manager, and Tester.
# 12. Create a parent class Ticket with method calculate_price(). Override it in BusTicket, TrainTicket, and FlightTicket.
# 13. Create a parent class Order with method calculate_discount(). Override it in RegularCustomer and PremiumCustomer.
# 14. Create a parent class Report with method generate_report(). Override it in PDFReport, ExcelReport, and CSVReport.
# 15. Build a complete payment system using inheritance, method overriding, super(), and polymorphism.