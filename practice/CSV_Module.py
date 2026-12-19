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

import csv

with open("Employees.csv")

# Exercise 8: Filter Products
# - Create a CSV file containing product names and prices.
# - Ask the user to enter a maximum price.
# - Display only products whose prices are below that amount.
# Exercise 9: Append New Records
# - Create a CSV file containing student information.
# - Ask the user to enter a new student record.
# - Append the record without deleting existing data.
# - Display all records.
# Exercise 10: Update CSV Data
# - Create an employee CSV file.
# - Ask the user for an employee ID.
# - Update that employee's salary.
# - Preserve all other employee records.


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
# Exercise 13: CSV Sorting System
# - Create an employee CSV file.
# - Sort employees by salary.
# - Sort employees alphabetically by name.
# - Save both results into separate CSV files.
# Exercise 14: Merge CSV Files
# - Create two CSV files containing student records.
# - Read both files.
# - Combine their records.
# - Avoid duplicate student IDs.
# - Save the combined data into merged_students.csv.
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