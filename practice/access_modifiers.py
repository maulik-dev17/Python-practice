# EASY — Exercises 1–5

# 1. Create a class Student with a public variable name. Access it outside the class.

# class Studenct:
#     def __init__(self):
#         self.name = "Rahul"
# s1 = Studenct()
# print(s1.name)

# 2. Create a class Employee with a protected variable _salary. Access it outside the class.

# class Employee:
#     def __init__(self):
#         self._salary = 85000
# e1 = Employee()
# print(e1._salary)

# 3. Create a class Bank with a private variable __balance. Try accessing it outside the class.

# class Bank:
#     def __init__(self):
#         self.__balance = 75000
# b1 = Bank()
# print(b1.__balance)

# 4. Create a class Car with public variables brand and color. Display both.

# class Car:
#     def __init__(self):
#         self.brand = "Toyota"
#         self.color = "red"
# c1 = Car()
# print("Color :", c1.color)
# print("Brand :", c1.brand)

# 5. Create a class Person with public, protected, and private variables. Display all three inside the class.

# class Person:
#     def __init__(self):
#         self.name = "Amit"
#         self._age = 22
#         self.__salary = 25000

#     def display(self):
#         print("Public:", self.name)
#         print("Protected:", self._age)
#         print("Private:", self.__salary)

# p1 = Person()
# p1.display()


# MEDIUM — Exercises 6–10

# 6. Create a class Student with a protected variable _marks. Create a child class and access the variable.

# class Student :
#     def __init__(self):
#         self._marks = 85
# class Child(Student):
#     def display(self):
#         print("Marks :", self._marks)
# c1 = Child()
# c1.display()

# 7. Create a class Employee with a private variable __salary. Create a method to display the salary.

# class Employee : 
#     def __init__(self):
#         self.__salary = 25000
#     def display_salary(self):
#         print("Salary :", self.__salary)

# e1 = Employee()
# e1.display_salary()

# 8. Create a class BankAccount with private variable __account_number. Display it using a public method.

# class BankAccount : 
#     def __init__(self):
#         self.__account_number = 1221125698745
#     def show_account(self):
#         print("Bank Account :", self.__account_number)

# b1 = BankAccount()
# b1.show_account()

# 9. Create a parent class Animal with a protected variable _name. Access it through a child class Dog.

# class Animal :
#     def __init__(self):
#         self._name = "Dog"

# class Dog(Animal) :
#     def display(self):
#         print("Animal Name :", self._name)

# d1 = Dog()
# d1.display()

# 10. Create a class Mobile with public, protected, and private variables. Write separate methods to access them.

# class Mobile :
#     def __init__(self):
#         self.brand = "Sumsung"
#         self.module = "M55"
#         self._price = 30000
#         self.__password = 1234
    
#     def Public_Details(self):
#         print("Brand :", self.brand)
#         print("Module :", self.module)

#     def Protected_Details(self):
#         print("Price :", self._price)
        
#     def Privete_Details(self):
#         print("Password :", self.__password)

# m1 = Mobile()

# m1.Public_Details()
# m1.Protected_Details()
# m1.Privete_Details()


# ADVANCED — Exercises 11–15

# 11. Create a BankAccount class where the balance is private. Allow deposits and withdrawals using public methods.
# 12. Create a parent class Person with private variable __age. Try accessing it from a child class and understand the result.
# 13. Create a class Employee with private salary and implement a public method to update salary.
# 14. Create a class ATM with private PIN and balance. Allow users to withdraw money only after PIN verification.
# 15. Create a class School with public, protected, and private data. Implement a child class that demonstrates their accessibility.