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

# class Bank:
#     def interest_rate(self):
#         print("General bank interest rate: 5%")

# class SBI(Bank):
#     def interest_rate(self):
#         print("SBI interest rate: 6.5%")

# class HDFC(Bank):
#     def interest_rate(self):
#         print("HDFC interest rate: 7%")

# class ICICI(Bank):
#     def interest_rate(self):
#         print("ICICI interest rate: 7.5%")


# bank = Bank()
# sbi = SBI()
# hdfc = HDFC()
# icici = ICICI()

# bank.interest_rate()
# sbi.interest_rate()
# hdfc.interest_rate()
# icici.interest_rate()
        
# 7. Create a parent class Payment with method pay(). Override it in UPI, Cash, and Card.

# class Payment:
#     def pay(self):
#         print("Processing payment")

# class UPI(Payment):
#     def pay(self):
#         print("Payment completed using UPI")

# class Cash(Payment):
#     def pay(self):
#         print("Payment completed using Cash")

# class Card(Payment):
#     def pay(self):
#         print("Payment completed using Card")

# upi = UPI()
# cash = Cash()
# card = Card()

# upi.pay()
# cash.pay()
# card.pay()

# 8. Create a parent class Device with method power_on(). Override it in Laptop and Mobile. Use super().

# class Device:
#     def power_on(self):
#         print("Device is powering on")

# class Laptop(Device):
#     def power_on(self):
#         super().power_on()
#         print("Laptop is starting its operating system")

# class Mobile(Device):
#     def power_on(self):
#         super().power_on()
#         print("Mobile is starting its operating system")

# laptop = Laptop()
# mobile = Mobile()

# print("Laptop:")
# laptop.power_on()

# print("\nMobile:")
# mobile.power_on()

# 9. Create a parent class Animal with method eat(). Override it in Dog and call the parent method using super().

# class Animal:
#     def eat(self):
#         print("Animal is eating food")

# class Dog(Animal):
#     def eat(self):
#         super().eat()
#         print("Dog is eating meat")

# animal = Animal()
# dog = Dog()
# animal.eat()

# print()

# dog.eat()

# 10. Create a parent class Notification with method send_message(). Override it in Email and SMS.

# class Notification:
#     def send_message(self):
#         print("Sending notification")

# class Email(Notification):
#     def send_message(self):
#         print("Sending notification through Email")

# class SMS(Notification):
#     def send_message(self):
#         print("Sending notification through SMS")

# notification = Notification()
# email = Email()
# sms = SMS()

# notification.send_message()
# email.send_message()
# sms.send_message()

# ADVANCED — Exercises 11–15

# 11. Create a parent class Employee with method calculate_salary(). Override it in Developer, Manager, and Tester.

# class Employee:
#     def calculate_salary(self):
#         print("Calculating employee salary")

# class Developer(Employee):
#     def calculate_salary(self):
#         basic_salary = 40000
#         bonus = 10000
#         total = basic_salary + bonus
#         print("Developer Salary:", total)

# class Manager(Employee):
#     def calculate_salary(self):
#         basic_salary = 60000
#         bonus = 20000
#         total = basic_salary + bonus
#         print("Manager Salary:", total)

# class Tester(Employee):
#     def calculate_salary(self):
#         basic_salary = 30000
#         bonus = 5000
#         total = basic_salary + bonus
#         print("Tester Salary:", total)

# developer = Developer()
# manager = Manager()
# tester = Tester()

# developer.calculate_salary()
# manager.calculate_salary()
# tester.calculate_salary()

# 12. Create a parent class Ticket with method calculate_price(). Override it in BusTicket, TrainTicket, and FlightTicket.

# class Ticket:
#     def calculate_price(self):
#         print("Calculating ticket price")

# class BusTicket(Ticket):
#     def calculate_price(self):
#         distance = 100
#         rate = 2
#         price = distance * rate
#         print("Bus Ticket Price:", price)

# class TrainTicket(Ticket):
#     def calculate_price(self):
#         distance = 100
#         rate = 3
#         price = distance * rate
#         print("Train Ticket Price:", price)

# class FlightTicket(Ticket):
#     def calculate_price(self):
#         distance = 100
#         rate = 10
#         price = distance * rate
#         print("Flight Ticket Price:", price)

# bus = BusTicket()
# train = TrainTicket()
# flight = FlightTicket()

# bus.calculate_price()
# train.calculate_price()
# flight.calculate_price()

# 13. Create a parent class Order with method calculate_discount(). Override it in RegularCustomer and PremiumCustomer.

# class Order:
#     def calculate_discount(self, price):
#         print("No discount available")

# class RegularCustomer(Order):
#     def calculate_discount(self, price):
#         discount = price * 0.05
#         final_price = price - discount

#         print("Regular Customer Discount:", discount)
#         print("Final Price:", final_price)

# class PremiumCustomer(Order):
#     def calculate_discount(self, price):
#         discount = price * 0.20
#         final_price = price - discount

#         print("Premium Customer Discount:", discount)
#         print("Final Price:", final_price)

# regular = RegularCustomer()
# premium = PremiumCustomer()
# regular.calculate_discount(10000)
# print()
# premium.calculate_discount(10000)

# 14. Create a parent class Report with method generate_report(). Override it in PDFReport, ExcelReport, and CSVReport.

# class Report:
#     def generate_report(self):
#         print("Generating report")

# class PDFReport(Report):
#     def generate_report(self):
#         print("Generating PDF report")

# class ExcelReport(Report):
#     def generate_report(self):
#         print("Generating Excel report")

# class CSVReport(Report):
#     def generate_report(self):
#         print("Generating CSV report")

# pdf = PDFReport()
# excel = ExcelReport()
# csv = CSVReport()

# pdf.generate_report()
# excel.generate_report()
# csv.generate_report()

# 15. Build a complete payment system using inheritance, method overriding, super(), and polymorphism.

# class Payment:
#     def __init__(self, amount):
#         if amount <= 0:
#             raise ValueError("Amount must be greater than zero")
#         self.amount = amount
#     def pay(self):
#         print("Processing payment...")
#         print("Payment Amount:", self.amount)

# class UPIPayment(Payment):
#     def __init__(self, amount, upi_id):
#         super().__init__(amount)
#         self.upi_id = upi_id
#     def pay(self):
#         super().pay()
#         print("Payment Method: UPI")
#         print("UPI ID:", self.upi_id)
#         print("UPI Payment Successful!")

# class CardPayment(Payment):
#     def __init__(self, amount, card_number):
#         super().__init__(amount)
#         self.card_number = card_number
#     def pay(self):
#         super().pay()
#         print("Payment Method: Card")
#         print("Card Payment Successful!")

# class CashPayment(Payment):
#     def pay(self):
#         super().pay()
#         print("Payment Method: Cash")
#         print("Cash Payment Successful!")

# # Creating payment objects

# upi = UPIPayment(1000, "user@upi")
# card = CardPayment(2000, "****1234")
# cash = CashPayment(500)

# # Polymorphism

# payments = [upi, card, cash]
# for payment in payments:
#     print("\n--------------------")
#     payment.pay()