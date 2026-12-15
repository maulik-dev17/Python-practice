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

# class BankAccount:
#     def __init__(self, balance):
#         self.__balance = balance

#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount
#             print("Deposit successful!")
#         else:
#             print("Invalid deposit amount!")

#     def withdraw(self, amount):
#         if amount <= 0:
#             print("Invalid withdrawal amount!")
#         elif amount > self.__balance:
#             print("Insufficient balance!")
#         else:
#             self.__balance -= amount
#             print("Withdrawal successful!")

#     def get_balance(self):
#         return self.__balance

# account = BankAccount(50000)
# account.deposit(15000)
# account.withdraw(20000)

# print("Balance :", account.get_balance())

# 7. Create a Student class with private marks and getter and setter methods.

# class Student:
    
#     def __init__(self, marks):
#         self.__marks = 0
#         self.set_marks(marks)

#     def set_marks(self, marks):
#         if 0 <= marks <= 100:
#             self.__marks = marks
#             print("Marks updated successfully!")
#         else:
#             print("invalid marks!")

#     def get_marks(self):
#         return self.__marks

# student = Student(85)
# print("Marks:", student.get_marks())

# student.set_marks(95)
# print("Updated Marks:", student.get_marks())
    
# 8. Create an Employee class where salary cannot be set below 10,000.

# class Employee:

#     def __init__(self, salary):
#         self.__salary = 25000
#         self.set_salary(salary)

#     def set_salary(self, salary):
#         if salary >= 25000:
#             self.__salary = salary
#             print("Salary updated successfully!")
#         else:
#             print("Salary cannot be below 25000!")

#     def get_salary(self):
#         return self.__salary

# employee = Employee(25000)
# print("Salary:", employee.get_salary())

# employee.set_salary(28000)
# print("Current Salary:", employee.get_salary())

# 9. Create a Product class with private price. Allow updating the price only if it is greater than zero.

# class Product:

#     def __init__(self, price):
#         self.__price = 1
#         self.set_price(price)

#     def set_price(self, price):
#         if price > 0:
#             self.__price = price
#             print("Price updated successfully!")
#         else:
#             print("Price must be greater than zero!")

#     def get_price(self):
#         return self.__price

# product = Product(5500)
# print("Product Price :", product.get_price())

# product.set_price(2500)
# print("Updated Price :", product.get_price())
# product.set_price(-1000)

# 10. Create a Person class with private age. Allow setting age only between 1 and 100.

# class Person:

#     def __init__(self, age):
#         self.__age = 1
#         self.set_age(age)

#     def set_age(self, age):
#         if 1 <= age <= 100:
#             self.__age = age
#             print("Age updated successfully!")
#         else:
#             print("Age must be between 1 and 100!")

#     def get_age(self):
#         return self.__age

# person = Person(25)
# print("Age:", person.get_age())
# person.set_age(30)
# print("Updated Age:", person.get_age())
# person.set_age(150)

# ADVANCED — Exercises 11–15

# 11. Create a BankAccount class with private account number, PIN, and balance. Implement secure deposit and withdrawal methods.

# class BankAccount:

#     def __init__(self, account_number, pin, balance):
#         self.__account_number = account_number
#         self.__pin = pin
#         self.__balance = balance

#     def verify_pin(self, pin):
#         return self.__pin == pin

#     def deposit(self, amount, pin):
#         if not self.verify_pin(pin):
#             print("Incorrect PIN!")
#             return
#         if amount <= 0:
#             print("Invalid deposit amount!")
#             return
#         self.__balance += amount
#         print("Deposit successful!")

#     def withdraw(self, amount, pin):
#         if not self.verify_pin(pin):
#             print("Incorrect PIN!")
#             return
#         if amount <= 0:
#             print("Invalid withdrawal amount!")
#             return
#         if amount > self.__balance:
#             print("Insufficient balance!")
#             return
#         self.__balance -= amount
#         print("Withdrawal successful!")

#     def get_balance(self, pin):
#         if self.verify_pin(pin):
#             return self.__balance
#         return "Incorrect PIN!"

# account = BankAccount("123456789", 1234, 50000)
# account.deposit(5000, 1234)
# account.withdraw(10000, 1234)
# print("Balance:", account.get_balance(1234))
# print("Balance:", account.get_balance(1111))

# 12. Create a Library class with private book availability. Implement issue and return book functionality.

# class Library:
#     def __init__(self):
#         self.__books = {
#             "Python": True,
#             "Java": True,
#             "C++": True
#         }

#     def issue_book(self, book):
#         if book not in self.__books:
#             print("Book does not exist!")
#             return
#         if self.__books[book]:
#             self.__books[book] = False
#             print(book, "issued successfully!")
#         else:
#             print(book, "is not available!")

#     def return_book(self, book):
#         if book not in self.__books:
#             print("Book does not exist!")
#             return
#         if not self.__books[book]:
#             self.__books[book] = True
#             print(book, "returned successfully!")
#         else:
#             print(book, "was not issued!")

#     def show_books(self):
#         for book, available in self.__books.items():
#             status = "Available" if available else "Issued"
#             print(book, ":", status)

# library = Library()
# library.show_books()
# library.issue_book("Python")
# library.issue_book("Python")
# library.return_book("Python")
# library.show_books()

# 13. Create an EmployeeManagement class with private employee details and validation methods.

# class EmployeeManagement:

#     def __init__(self, emp_id, name, age, salary):
#         self.__emp_id = emp_id
#         self.__name = "Unknown"
#         self.__age = 18
#         self.__salary = 10000

#         self.set_name(name)
#         self.set_age(age)
#         self.set_salary(salary)

#     def set_name(self, name):
#         if isinstance(name, str) and name.strip():
#             self.__name = name
#         else:
#             print("Invalid employee name!")

#     def set_age(self, age):
#         if isinstance(age, int) and 18 <= age <= 65:
#             self.__age = age
#         else:
#             print("Invalid employee age!")

#     def set_salary(self, salary):
#         if isinstance(salary, (int, float)) and not isinstance(salary, bool) and salary >= 10000:
#             self.__salary = salary
#         else:
#             print("Invalid employee salary!")

#     def get_employee_details(self):
#         return {
#             "Employee ID": self.__emp_id,
#             "Name": self.__name,
#             "Age": self.__age,
#             "Salary": self.__salary
#         }

# employee = EmployeeManagement(101, "Rahul", 25, 30000)
# print(employee.get_employee_details())
# employee.set_salary(40000)
# employee.set_age(30)
# print(employee.get_employee_details())

# 14. Create a ShoppingCart class with private product list and total price. Implement add, remove, and calculate total methods.

# class ShoppingCart:

#     def __init__(self):
#         self.__products = {}
#         self.__total_price = 0

#     def add_product(self, name, price, quantity=1):
#         if not isinstance(name, str) or not name.strip():
#             print("Invalid product name!")
#             return
#         if isinstance(price, bool) or not isinstance(price, (int, float)) or price <= 0:
#             print("Invalid product price!")
#             return
#         if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
#             print("Invalid quantity!")
#             return
#         if name in self.__products:
#             self.__products[name]["quantity"] += quantity
#         else:
#             self.__products[name] = {
#                 "price": price,
#                 "quantity": quantity
#             }
#         self.calculate_total()
#         print(name, "added to cart!")

#     def remove_product(self, name):
#         if name in self.__products:
#             del self.__products[name]
#             self.calculate_total()
#             print(name, "removed from cart!")
#         else:
#             print("Product not found!")

#     def calculate_total(self):
#         self.__total_price = sum(
#             item["price"] * item["quantity"]
#             for item in self.__products.values()
#         )
#         return self.__total_price

#     def show_cart(self):
#         print("Products:", self.__products)
#         print("Total Price:", self.__total_price)


# cart = ShoppingCart()

# cart.add_product("Laptop", 50000, 1)
# cart.add_product("Mouse", 500, 2)
# cart.add_product("Keyboard", 1000, 1)

# cart.show_cart()
# cart.remove_product("Mouse")
# cart.show_cart()

# 15. Create a Hospital class with private patient information. Implement controlled methods to update and retrieve patient details.

# class Hospital:

#     def __init__(self):
#         self.__patients = {}

#     def add_patient(self, patient_id, name, age, disease):
#         if patient_id in self.__patients:
#             print("Patient already exists!")
#             return
#         if not isinstance(name, str) or not name.strip():
#             print("Invalid patient name!")
#             return
#         if isinstance(age, bool) or not isinstance(age, int) or not 1 <= age <= 120:
#             print("Invalid patient age!")
#             return
#         if not isinstance(disease, str) or not disease.strip():
#             print("Invalid disease information!")
#             return
#         self.__patients[patient_id] = {
#             "name": name,
#             "age": age,
#             "disease": disease
#         }
#         print("Patient added successfully!")

#     def update_patient(self, patient_id, name=None, age=None, disease=None):
#         if patient_id not in self.__patients:
#             print("Patient not found!")
#             return
#         if name is not None:
#             if not isinstance(name, str) or not name.strip():
#                 print("Invalid name!")
#                 return
#         if age is not None:
#             if isinstance(age, bool) or not isinstance(age, int) or not 1 <= age <= 120:
#                 print("Invalid age!")
#                 return
#         if disease is not None:
#             if not isinstance(disease, str) or not disease.strip():
#                 print("Invalid disease!")
#                 return
#         if name is not None:
#             self.__patients[patient_id]["name"] = name
#         if age is not None:
#             self.__patients[patient_id]["age"] = age
#         if disease is not None:
#             self.__patients[patient_id]["disease"] = disease
#         print("Patient details updated successfully!")

#     def get_patient(self, patient_id):
#         if patient_id in self.__patients:
#             return self.__patients[patient_id].copy()
#         return "Patient not found!"

#     def show_all_patients(self):
#         for patient_id, details in self.__patients.items():
#             print("Patient ID:", patient_id)
#             print("Details:", details)


# hospital = Hospital()

# hospital.add_patient(101, "Rahul", 25, "Fever")
# hospital.add_patient(102, "Amit", 30, "Cold")
# print(hospital.get_patient(101))
# hospital.update_patient(101, age=26, disease="Recovered")
# print(hospital.get_patient(101))
# hospital.show_all_patients()