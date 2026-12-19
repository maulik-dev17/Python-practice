# Beginner level — Exercises 1–5

# Beginner

# Exercise 1: Create a CSV File
# - Import the CSV module.
# - Create a file called students.csv.
# - Add three columns: ID, Name, and Age.
# - Write five student records.

# import csv

# with open("Students.csv", "w", newline="") as file:

#     writer = csv.writer(file)
#     writer.writerow(["Id", "Name", "Age"])

#     students = [
#         [1, "Rahul", 21],
#         [2, "Amit", 20],
#         [3, "Priya", 22],
#         [4, "Neha", 23],
#         [5, "Karan", 21]
#     ]

#     writer.writerows(students)

# print("Student CSV file created successfully!")

# Exercise 2: Write a Single Row
# - Create a CSV file called employees.csv.
# - Add the header: ID, Name, Salary.
# - Use writerow() to insert one employee record.

# import csv

# with open("employees.csv", "w", newline="") as file:

#     writer = csv.writer(file)
#     writer.writerow(["ID", "Name", "Salary"])
#     writer.writerow([101, "Rahul", 45000])

# print("Employee record inserted successfull!")

# Exercise 3: Write Multiple Rows
# - Create a CSV file containing product information.
# - Add columns: Product_ID, Product_Name, Price.
# - Use writerows() to insert at least ten products.

# import csv 

# with open("products.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["Product_id", "Product_Name", "price"])

#     products = [
#         [1, "Laptop", 55000],
#         [2, "Mobile", 25000],
#         [3, "Keyboard", 1500],
#         [4, "Mouse", 800],
#         [5, "Monitor", 12000],
#         [6, "Headphones", 2000],
#         [7, "Printer", 10000],
#         [8, "Tablet", 18000],
#         [9, "Speaker", 3000],
#         [10, "Webcam", 2500]
#     ]

#     writer.writerow(products)

# print("10 product inserted successfully!")

# Exercise 4: Read CSV Data
# - Create a CSV file containing five student records.
# - Open it using the CSV module.
# - Read the records.
# - Display every row.

# import csv

# with open("students.csv", "w", newline="") as file:

#     writer = csv.writer(file)
#     writer.writerow(["ID", "Name", "Age"])
#     writer.writerows([
#         [1, "Rahul", 21],
#         [2, "Amit", 22],
#         [3, "Priya", 20],
#         [4, "Neha", 23],
#         [5, "Karan", 21]
#     ])

# with open("students.csv", "r", newline="") as file:

#     reader = csv.reader(file)
#     for row in reader:
#         print(row)

# Exercise 5: Skip the Header
# - Create a CSV file containing student information.
# - Read the file using csv.reader().
# - Skip the header row.
# - Display only student records.

# import csv

# with open("students.csv", "r", newline="") as file:
#     reader = csv.reader(file)
#     next(reader)

#     for row in reader:
#         print(row)


# Intermediate level — Exercises 6–10

# Intermediate

# Exercise 6: Calculate Total Salary
# - Create an employee CSV file.
# - Store employee names and salaries.
# - Read all records.
# - Calculate the total salary.
# - Display the result.import csv

# import csv

# with open("employees.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["Name", "Salary"])
#     writer.writerows([
#         ["Rahul", 30000],
#         ["Amit", 40000],
#         ["Priya", 50000],
#         ["Neha", 35000],
#         ["Karan", 45000]
#     ])

# # Calculate total salary
# total_salary = 0
# with open("employees.csv", "r", newline="") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         salary = int(row["Salary"])
#         total_salary += salary
# print("Total Salary:", total_salary)

# Exercise 7: Find the Highest Salary
# - Create a CSV file containing at least ten employees.
# - Read employee records.
# - Find the employee with the highest salary.
# - Display their name and salary.

# import csv

# with open("employees.csv", "w", newline="") as file:

#     writer = csv.writer(file)
#     writer.writerow(["ID", "Name", "Salary"])

#     employees = [
#         [1, "Rahul", 30000],
#         [2, "Amit", 45000],
#         [3, "Priya", 60000],
#         [4, "Neha", 35000],
#         [5, "Karan", 50000],
#         [6, "Rohit", 75000],
#         [7, "Anjali", 55000],
#         [8, "Vijay", 40000],
#         [9, "Sneha", 65000],
#         [10, "Arjun", 80000]
#     ]

#     writer.writerows(employees)

# highest_employee = None
# with open("employees.csv", "r", newline="") as file:
#     reader = csv.DictReader(file)
#     for employee in reader:
#         salary = int(employee["Salary"])
#         if highest_employee is None or salary > int(highest_employee["Salary"]):
#             highest_employee = employee

# print("Highest Salary Employee:")
# print("Name:", highest_employee["Name"])
# print("Salary:", highest_employee["Salary"])

# Exercise 8: Filter Products

# - Create a CSV file containing product names and prices.
# - Ask the user to enter a maximum price.
# - Display only products whose prices are below that amount.

# import csv

# with open("products.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["Product_Name", "Price"])

#     writer.writerows([
#         ["Laptop", 55000],
#         ["Mobile", 25000],
#         ["Keyboard", 1500],
#         ["Mouse", 800],
#         ["Monitor", 12000],
#         ["Headphones", 2000],
#         ["Printer", 10000]       
#     ])

# max_price = float(input("Enter maximum price: "))

# with open("products.csv", "r", newline="") as file:
#     reader = csv.DictReader(file)
#     print("\nProducts below", max_price)
#     for product in reader:
#         price = float(product["Price"])
#         if price < max_price:
#             print(
#                 product["Product_Name"],
#                 "-",
#                 price
#             )

# Exercise 9: Append New Records

# - Create a CSV file containing student information.
# - Ask the user to enter a new student record.
# - Append the record without deleting existing data.
# - Display all records.

# import csv

# try:
#     with open("students.csv", "x", newline="") as file:
#         writer = csv.writer(file)
#         writer.writerow(["ID", "Name", "Age"])
#         writer.writerows([
#             [1, "Rahul", 21],
#             [2, "Amit", 22]
#         ])
# except FileExistsError:
#     pass

# student_id = input("Enter student ID: ")
# name = input("Enter student name: ")
# age = input("Enter student age: ")

# # Append new record
# with open("students.csv", "a", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow([student_id, name, age])

# print("\nStudent added successfully!")

# with open("students.csv", "r", newline="") as file:
#     reader = csv.reader(file)
#     for row in reader:
#         print(row)

# Exercise 10: Update CSV Data
# - Create an employee CSV file.
# - Ask the user for an employee ID.
# - Update that employee's salary.
# - Preserve all other employee records.

# import csv

# with open("employees.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["ID", "Name", "Salary"])
#     writer.writerows([
#         [101, "Rahul", 30000],
#         [102, "Amit", 40000],
#         [103, "Priya", 50000],
#         [104, "Neha", 35000]
#     ])

# search_id = input("Enter employee ID: ")
# new_salary = input("Enter new salary: ")
# updated = False
# employees = []

# with open("employees.csv", "r", newline="") as file:
#     reader = csv.DictReader(file)
#     for employee in reader:
#         if employee["ID"] == search_id:
#             employee["Salary"] = new_salary
#             updated = True
#         employees.append(employee)

# if updated:
#     with open("employees.csv", "w", newline="") as file:
#         fieldnames = ["ID", "Name", "Salary"]
#         writer = csv.DictWriter(file, fieldnames=fieldnames)
#         writer.writeheader()
#         writer.writerows(employees)
#     print("Employee salary updated successfully!")

# else:
#     print("Employee ID not found!")

# with open("employees.csv", "r", newline="") as file:
#     reader = csv.reader(file)
#     for row in reader:
#         print(row)


# Advanced level — Exercises 11–15
# Advanced
# Exercise 11: CSV Data Analysis

# Create a sales CSV file.

# Columns:
# - Product
# - Quantity
# - Price
# - Total
# Requirements:
# - Read all records.
# - Calculate total sales.
# - Find the highest-selling product by revenue.
# - Calculate average sales.
# - Display a summary report.

# import csv

# with open("sales.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["Product", "Quantity", "Price", "Total"])
#     sales = [
#         ["Laptop", 5, 50000, 250000],
#         ["Mobile", 10, 20000, 200000],
#         ["Keyboard", 20, 1000, 20000],
#         ["Mouse", 30, 500, 15000],
#         ["Monitor", 8, 10000, 80000],
#         ["Headphones", 15, 2000, 30000]
#     ]
#     writer.writerows(sales)

# total_sales = 0
# total_records = 0

# highest_product = None

# with open("sales.csv", "r", newline="") as file:

#     reader = csv.DictReader(file)

#     for row in reader:

#         revenue = float(row["Total"])

#         total_sales += revenue
#         total_records += 1

#         if highest_product is None or revenue > float(highest_product["Total"]):

#             highest_product = row

# average_sales = total_sales / total_records if total_records else 0

# print("\n========== SALES REPORT ==========")
# print("Total Sales:", total_sales)
# print("Average Sales:", average_sales)
# print("Highest Revenue Product:", highest_product["Product"])
# print("Highest Revenue:", highest_product["Total"])
# print("Total Products:", total_records)
# print("==================================")

# Exercise 12: CSV Data Cleaning

# Create a CSV file containing:
# - Missing values.
# - Duplicate records.
# - Extra spaces.
# - Incorrect data formats.
# Requirements:
# - Remove duplicate records.
# - Clean extra spaces.
# - Identify missing values.
# - Validate numeric fields.
# - Save cleaned data into a new CSV file.

# import csv

# with open("dirty_students.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["ID", "Name", "Age", "Marks"])
#     writer.writerows([
#         [1, " Rahul ", 21, 85],
#         [2, "Amit", 22, 90],
#         [3, "Priya", "", 88],
#         [4, " Neha ", 23, 95],
#         [2, "Amit", 22, 90],
#         [5, "Karan", "Twenty", 80],
#         [6, " Sneha ", 24, 92],
#         [7, "", 21, 75]
#     ])

# cleaned_records = []
# seen_ids = set()

# with open("dirty_students.csv", "r", newline="") as file:
#     reader = csv.DictReader(file)
#     for row in reader:

#         row = {
#             key: value.strip()
#             for key, value in row.items()
#         }

#         if any(value == "" for value in row.values()):
#             print("Missing value:", row)
#             continue

#         if row["ID"] in seen_ids:
#             print("Duplicate record:", row)
#             continue

#         try:
#             int(row["ID"])
#             int(row["Age"])
#             float(row["Marks"])
#         except ValueError:
#             print("Invalid numeric data:", row)
#             continue
#         seen_ids.add(row["ID"])
#         cleaned_records.append(row)

# with open("cleaned_students.csv", "w", newline="") as file:
#     fieldnames = ["ID", "Name", "Age", "Marks"]
#     writer = csv.DictWriter(file, fieldnames=fieldnames)
#     writer.writeheader()
#     writer.writerows(cleaned_records)

# print("\nCSV cleaning completed!")

# Exercise 13: CSV Sorting System
# - Create an employee CSV file.
# - Sort employees by salary.
# - Sort employees alphabetically by name.
# - Save both results into separate CSV files.

# import csv

# with open("employees.csv", "w", newline="") as file:

#     writer = csv.writer(file)
#     writer.writerow(["ID", "Name", "Salary"])
#     writer.writerows([
#         [1, "Rahul", 30000],
#         [2, "Amit", 50000],
#         [3, "Priya", 45000],
#         [4, "Neha", 60000],
#         [5, "Karan", 35000]
#     ])

# employees = []

# with open("employees.csv", "r", newline="") as file:
#     reader = csv.DictReader(file)
#     employees = list(reader)

# salary_sorted = sorted(
#     employees,
#     key=lambda employee: float(employee["Salary"])
# )

# with open("salary_sorted.csv", "w", newline="") as file:
#     fieldnames = ["ID", "Name", "Salary"]
#     writer = csv.DictWriter(file, fieldnames=fieldnames)
#     writer.writeheader()
#     writer.writerows(salary_sorted)

# name_sorted = sorted(
#     employees,
#     key=lambda employee: employee["Name"].lower()
# )

# with open("name_sorted.csv", "w", newline="") as file:
#     fieldnames = ["ID", "Name", "Salary"]
#     writer = csv.DictWriter(file, fieldnames=fieldnames)
#     writer.writeheader()
#     writer.writerows(name_sorted)

# print("Employees sorted successfully!")
# print("\nSalary Sorted:")
# for employee in salary_sorted:
#     print(employee)
# print("\nName Sorted:")
# for employee in name_sorted:
#     print(employee)

# Exercise 14: Merge CSV Files
# - Create two CSV files containing student records.
# - Read both files.
# - Combine their records.
# - Avoid duplicate student IDs.
# - Save the combined data into merged_students.csv.

# import csv

# with open("students_1.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["ID", "Name", "Age"])
#     writer.writerows([
#         [1, "Rahul", 21],
#         [2, "Amit", 22],
#         [3, "Priya", 20]
#     ])

# with open("students_2.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["ID", "Name", "Age"])
#     writer.writerows([
#         [3, "Priya", 20],
#         [4, "Neha", 23],
#         [5, "Karan", 21]
#     ])

# merged_students = []
# seen_ids = set()

# files = ["students_1.csv", "students_2.csv"]

# for filename in files:
#     with open(filename, "r", newline="") as file:
#         reader = csv.DictReader(file)
#         for student in reader:
#             student_id = student["ID"]
#             if student_id not in seen_ids:
#                 seen_ids.add(student_id)
#                 merged_students.append(student)

# with open("merged_students.csv", "w", newline="") as file:
#     fieldnames = ["ID", "Name", "Age"]
#     writer = csv.DictWriter(file, fieldnames=fieldnames)
#     writer.writeheader()
#     writer.writerows(merged_students)

# print("CSV files merged successfully!")
# for student in merged_students:
#     print(student)

# Exercise 15: Inventory Management System

# Build an inventory management application using CSV.

# Requirements:
# - Add products.
# - Display products.
# - Search products by ID.
# - Update product quantities.
# - Update product prices.
# - Delete products.
# - Calculate total inventory value.
# - Store all data permanently in a CSV file.


# import csv
# import os

# FILE_NAME = "inventory.csv"

# FIELDNAMES = ["ID", "Name", "Quantity", "Price"]


# # ==================================
# # 1. Initialize CSV File
# # ==================================

# def initialize_file():

#     if not os.path.exists(FILE_NAME):

#         with open(FILE_NAME, "w", newline="") as file:

#             writer = csv.DictWriter(
#                 file,
#                 fieldnames=FIELDNAMES
#             )

#             writer.writeheader()


# # ==================================
# # 2. Read All Products
# # ==================================

# def load_products():

#     products = []

#     with open(FILE_NAME, "r", newline="") as file:

#         reader = csv.DictReader(file)

#         for row in reader:
#             products.append(row)

#     return products


# # ==================================
# # 3. Save Products
# # ==================================

# def save_products(products):

#     with open(FILE_NAME, "w", newline="") as file:

#         writer = csv.DictWriter(
#             file,
#             fieldnames=FIELDNAMES
#         )

#         writer.writeheader()

#         writer.writerows(products)


# # ==================================
# # 4. Add Product
# # ==================================

# def add_product():

#     products = load_products()

#     product_id = input("Enter product ID: ").strip()

#     # Check duplicate ID
#     for product in products:

#         if product["ID"] == product_id:

#             print("Product ID already exists!")
#             return

#     name = input("Enter product name: ").strip()

#     try:

#         quantity = int(input("Enter quantity: "))

#         price = float(input("Enter price: "))

#         if not product_id or not name:
#             print("ID and name cannot be empty!")
#             return

#         if quantity < 0 or price < 0:
#             print("Quantity and price cannot be negative!")
#             return

#     except ValueError:

#         print("Invalid numeric input!")
#         return

#     new_product = {
#         "ID": product_id,
#         "Name": name,
#         "Quantity": quantity,
#         "Price": price
#     }

#     products.append(new_product)

#     save_products(products)

#     print("Product added successfully!")


# # ==================================
# # 5. Display Products
# # ==================================

# def display_products():

#     products = load_products()

#     if not products:

#         print("No products available!")
#         return

#     print("\n========== INVENTORY ==========")

#     for product in products:

#         print(
#             f"ID: {product['ID']} | "
#             f"Name: {product['Name']} | "
#             f"Quantity: {product['Quantity']} | "
#             f"Price: {product['Price']}"
#         )

#     print("===============================")


# # ==================================
# # 6. Search Product
# # ==================================

# def search_product():

#     product_id = input("Enter product ID: ").strip()

#     products = load_products()

#     for product in products:

#         if product["ID"] == product_id:

#             print("\nProduct Found!")

#             print("ID:", product["ID"])
#             print("Name:", product["Name"])
#             print("Quantity:", product["Quantity"])
#             print("Price:", product["Price"])

#             return

#     print("Product not found!")


# # ==================================
# # 7. Update Quantity
# # ==================================

# def update_quantity():

#     product_id = input("Enter product ID: ").strip()

#     products = load_products()

#     for product in products:

#         if product["ID"] == product_id:

#             try:

#                 quantity = int(
#                     input("Enter new quantity: ")
#                 )

#                 if quantity < 0:
#                     print("Quantity cannot be negative!")
#                     return

#                 product["Quantity"] = quantity

#                 save_products(products)

#                 print("Quantity updated successfully!")

#             except ValueError:

#                 print("Invalid quantity!")

#             return

#     print("Product not found!")


# # ==================================
# # 8. Update Price
# # ==================================

# def update_price():

#     product_id = input("Enter product ID: ").strip()

#     products = load_products()

#     for product in products:

#         if product["ID"] == product_id:

#             try:

#                 price = float(
#                     input("Enter new price: ")
#                 )

#                 if price < 0:
#                     print("Price cannot be negative!")
#                     return

#                 product["Price"] = price

#                 save_products(products)

#                 print("Price updated successfully!")

#             except ValueError:

#                 print("Invalid price!")

#             return

#     print("Product not found!")


# # ==================================
# # 9. Delete Product
# # ==================================

# def delete_product():

#     product_id = input("Enter product ID: ").strip()

#     products = load_products()

#     updated_products = [
#         product for product in products
#         if product["ID"] != product_id
#     ]

#     if len(products) == len(updated_products):

#         print("Product not found!")

#         return

#     save_products(updated_products)

#     print("Product deleted successfully!")


# # ==================================
# # 10. Calculate Inventory Value
# # ==================================

# def calculate_inventory_value():

#     products = load_products()

#     total_value = 0

#     for product in products:

#         quantity = int(product["Quantity"])

#         price = float(product["Price"])

#         total_value += quantity * price

#     print("\nTotal Inventory Value:", total_value)


# # ==================================
# # 11. Main Menu
# # ==================================

# def main():

#     initialize_file()

#     while True:

#         print("\n========== INVENTORY MANAGEMENT ==========")

#         print("1. Add Product")
#         print("2. Display Products")
#         print("3. Search Product")
#         print("4. Update Quantity")
#         print("5. Update Price")
#         print("6. Delete Product")
#         print("7. Calculate Inventory Value")
#         print("8. Exit")

#         print("==========================================")

#         choice = input("Enter your choice: ").strip()

#         if choice == "1":

#             add_product()

#         elif choice == "2":

#             display_products()

#         elif choice == "3":

#             search_product()

#         elif choice == "4":

#             update_quantity()

#         elif choice == "5":

#             update_price()

#         elif choice == "6":

#             delete_product()

#         elif choice == "7":

#             calculate_inventory_value()

#         elif choice == "8":

#             print("Thank you for using Inventory Management!")

#             break

#         else:

#             print("Invalid choice! Please try again.")


# # ==================================
# # Program Entry Point
# # ==================================

# if __name__ == "__main__":

#     main()
