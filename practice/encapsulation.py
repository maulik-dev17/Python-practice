# EASY — Exercises 1–5

# 1. Create a class Student with name and marks. Display the details using a method.

# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks
        
#     def display_datails(self):
#         print("student Name :", self.name)
#         print("student Marks :", self.marks)
        
# student = Student("Rahul", 85)
# student.display_datails()
        
# 2. Create a class BankAccount with a private balance variable.

# class BankAccount:
#     def __init__(self, balance):
#         self.__balance = balance
#     def display_balance(self):
#         print("Account Balance :", self.__balance)
        
# account = BankAccount(10000)
# account.display_balance()

# 3. Create a class Employee with private salary and a getter method.

# class Employee:
#     def __init__(self, salary):
#         self.__salary = salary
#     def get_salary(self):
#         return self.__salary

# employee = Employee(50000)
# print("Employee Salary :", employee.get_salary())

# 4. Create a class Person with private age. Display age using a public method.

# class Person:
#     def __init__(self, age):
#         self.__age = age
#     def display_age(self):
#         print("Person Age:", self.__age)

# person = Person(25)
# person.display_age()

# 5. Create a class Mobile with private price. Display its price using a getter method.

# class Mobile:
#     def __init__(self, brand, price):
#         self.brand = brand
#         self.__price = price
#     def get_price(self):
#         return self.__price
#     def display_details(self):
#         print("Brand:", self.brand)
#         print("Price:", self.get_price())

# mobile = Mobile("Samsung", 25000)
# mobile.display_details()

# MEDIUM — Exercises 6–10

# 6. Create a BankAccount class with deposit and withdraw methods.
# 7. Create a Student class with private marks and getter and setter methods.
# 8. Create an Employee class where salary cannot be set below 10,000.
# 9. Create a Product class with private price. Allow updating the price only if it is greater than zero.
# 10. Create a Person class with private age. Allow setting age only between 1 and 100.

# ADVANCED — Exercises 11–15

# 11. Create a BankAccount class with private account number, PIN, and balance. Implement secure deposit and withdrawal methods.
# 12. Create a Library class with private book availability. Implement issue and return book functionality.
# 13. Create an EmployeeManagement class with private employee details and validation methods.
# 14. Create a ShoppingCart class with private product list and total price. Implement add, remove, and calculate total methods.
# 15. Create a Hospital class with private patient information. Implement controlled methods to update and retrieve patient details.