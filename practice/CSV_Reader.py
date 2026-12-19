# Beginner level — Exercises 1–5
# Beginner
# Exercise 1: Basic CSV Reader
# - Create a CSV file containing five students.
# - Import the CSV module.
# - Use csv.reader() to read the file.
# - Print every row.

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

# Exercise 2: Access Individual Columns

# Create a CSV file containing:

# ID, Name, Age, City

# Requirements:
# - Read the file.
# - Display only student names.
# - Display only student cities.

# import csv

# with open("students.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["ID", "Name", "Age", "City"])
#     writer.writerows([
#         [1, "Rahul", 21, "Ahmedabad"],
#         [2, "Amit", 22, "Surat"],
#         [3, "Priya", 20, "Rajkot"],
#         [4, "Neha", 23, "Vadodara"],
#         [5, "Karan", 21, "Gandhinagar"]        
#     ])

# with open("students.csv", "r", newline="") as file:
#     reader = csv.reader(file)
#     next(reader)
#     print("Student Names: ")

#     for row in reader:
#         print(row[1])

# with open("students.csv", "r", newline="") as file:
#     reader = csv.reader(file)
#     next(reader)
#     print("\nStudent Cities:")

#     for row in reader:
#         print(row[3])

# Exercise 3: Skip Header Using next()
# - Create a CSV file containing ten records.
# - Use next() to skip the header.
# - Display only data rows.

# import csv

# with open("students.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["ID", "Name", "Age"])
#     writer.writerows([
#         [1, "Rahul", 21],
#         [2, "Amit", 22],
#         [3, "Priya", 20],
#         [4, "Neha", 23],
#         [5, "Karan", 21],
#         [6, "Rohit", 24],
#         [7, "Sneha", 22],
#         [8, "Vijay", 25],
#         [9, "Anjali", 20],
#         [10, "Arjun", 23]        
#     ])

# with open("students.csv", "r", newline="") as file:
#     reader = csv.reader(file)
#     next(reader)
#     print("student Records :")

#     for row in reader:
#         print(row)

# Exercise 4: Count CSV Records
# - Create a CSV file containing employee records.
# - Use csv.reader().
# - Count the total number of data records.
# - Do not include the header in the count.

# import csv

# with open("employees.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["ID", "Name", "Department", "Salary"])
#     writer.writerows([
#         [101, "Rahul", "IT", 40000],
#         [102, "Amit", "HR", 35000],
#         [103, "Priya", "Finance", 50000],
#         [104, "Neha", "IT", 45000],
#         [105, "Karan", "HR", 38000],
#         [106, "Rohit", "Finance", 55000]
#     ])
# count = 0

# with open("employees.csv", "r", newline="") as file:
#     reader = csv.reader(file)
#     next(reader)

#     for row in reader:
#         count += 1

# print("Total Employees:", count)

# Exercise 5: Display Specific Records
# - Create a CSV file containing ten students.
# - Ask the user to enter a student ID.
# - Search the CSV file.
# - Display the matching student's complete record.
# Intermediate level — Exercises 6–10
# Intermediate

# import csv

# with open("students.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["ID", "Name", "Age", "City"])
#     writer.writerows([
#         [1, "Rahul", 21, "Ahmedabad"],
#         [2, "Amit", 22, "Surat"],
#         [3, "Priya", 20, "Rajkot"],
#         [4, "Neha", 23, "Vadodara"],
#         [5, "Karan", 21, "Gandhinagar"],
#         [6, "Rohit", 24, "Ahmedabad"],
#         [7, "Sneha", 22, "Surat"],
#         [8, "Vijay", 25, "Rajkot"],
#         [9, "Anjali", 20, "Vadodara"],
#         [10, "Arjun", 23, "Ahmedabad"]
#     ])

# # Search student
# search_id = input("Enter Student ID: ")
# found = False

# with open("students.csv", "r", newline="") as file:
#     reader = csv.reader(file)
#     next(reader)
#     for row in reader:
#         if row[0] == search_id:
#             print("\nStudent Found!")
#             print("ID:", row[0])
#             print("Name:", row[1])
#             print("Age:", row[2])
#             print("City:", row[3])
#             found = True
#             break

# if not found:
#     print("Student not found!")

# Exercise 6: Use DictReader
# - Create a student CSV file.
# - Read it using csv.DictReader().
# - Display every student's name and age.
# - Access values using column names.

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
#     reader = csv.DictReader(file)

#     for student in reader:
#         print(
#             "Name:", student["Name"],
#             "| Age:", student["Age"]
#         )

# Exercise 7: Filter Students by Age
# - Create a CSV file containing at least ten students.
# - Ask the user to enter an age.
# - Display students older than that age.

# import csv

# with open("students.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["ID", "Name", "Age"])
#     writer.writerows([
#         [1, "Rahul", 21],
#         [2, "Amit", 22],
#         [3, "Priya", 19],
#         [4, "Neha", 23],
#         [5, "Karan", 18],
#         [6, "Rohit", 24],
#         [7, "Sneha", 20],
#         [8, "Vijay", 25],
#         [9, "Anjali", 21],
#         [10, "Arjun", 26]
#     ])

# age_limit = int(input("Enter age: "))

# with open("students.csv", "r", newline="") as file:
#     reader = csv.DictReader(file)
#     print("\nStudents older than", age_limit)
#     found = False
#     for student in reader:

#         if int(student["Age"]) > age_limit:
#             print(
#                 student["Name"],
#                 "-",
#                 student["Age"]
#             )
#             found = True

#     if not found:
#         print("No students found!")

# Exercise 8: Find a Specific Employee
# - Create an employee CSV file.
# - Use DictReader.
# - Search for an employee using their ID.
# - Display their name, department, and salary.

# import csv

# with open("employees.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["ID", "Name", "Department", "Salary"])
#     writer.writerows([
#         [101, "Rahul", "IT", 40000],
#         [102, "Amit", "HR", 35000],
#         [103, "Priya", "Finance", 50000],
#         [104, "Neha", "IT", 45000],
#         [105, "Karan", "Marketing", 38000]
#     ])

# search_id = input("Enter Employee ID: ")
# found = False

# with open("employees.csv", "r", newline="") as file:
#     reader = csv.DictReader(file)
#     for employee in reader:
#         if employee["ID"] == search_id:
#             print("\nEmployee Found!")
#             print("Name:", employee["Name"])
#             print("Department:", employee["Department"])
#             print("Salary:", employee["Salary"])
#             found = True
#             break

# if not found:
#     print("Employee not found!")

# Exercise 9: Calculate Average Marks
# - Create a CSV file containing student names and marks.
# - Read the records using DictReader.
# - Calculate the average marks.
# - Display the result.

# import csv

# with open("students.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["ID", "Name", "Marks"])
#     writer.writerows([
#         [1, "Rahul", 85],
#         [2, "Amit", 90],
#         [3, "Priya", 95],
#         [4, "Neha", 80],
#         [5, "Karan", 75],
#         [6, "Rohit", 88],
#         [7, "Sneha", 92],
#         [8, "Vijay", 78]
#     ])

# total_marks = 0
# total_students = 0

# with open("students.csv", "r", newline="") as file:
#     reader = csv.DictReader(file)
#     for student in reader:
#         marks = float(student["Marks"])
#         total_marks += marks
#         total_students += 1

# if total_students > 0:
#     average = total_marks / total_students
#     print("Total Marks:", total_marks)
#     print("Total Students:", total_students)
#     print("Average Marks:", round(average, 2))
# else:
#     print("No student records found!")

# Exercise 10: Find Top Three Students
# - Create a CSV file containing at least ten student records.
# - Read their marks.
# - Sort students by marks in descending order.
# - Display the top three students.
# Advanced level — Exercises 11–15
# Advanced

# import csv

# with open("students.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["ID", "Name", "Marks"])
#     writer.writerows([
#         [1, "Rahul", 85],
#         [2, "Amit", 90],
#         [3, "Priya", 95],
#         [4, "Neha", 80],
#         [5, "Karan", 75],
#         [6, "Rohit", 88],
#         [7, "Sneha", 92],
#         [8, "Vijay", 78],
#         [9, "Anjali", 98],
#         [10, "Arjun", 89]
#     ])

# with open("students.csv", "r", newline="") as file:
#     reader = csv.DictReader(file)
#     students = list(reader)

# top_students = sorted(
#     students,
#     key=lambda student: float(student["Marks"]),
#     reverse=True
# )

# print("\n========== TOP THREE STUDENTS ==========")
# for student in top_students[:3]:
#     print(
#         "Name:", student["Name"],
#         "| Marks:", student["Marks"]
#     )

# Exercise 11: Department-Wise Employee Analysis

# Create an employee CSV file.

# Columns:
# - Employee ID
# - Name
# - Department
# - Salary
# Requirements:
# - Count employees in each department.
# - Calculate average salary per department.
# - Find the highest-paid employee in each department.

# import csv

# with open("employees.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow([
#         "Employee ID",
#         "Name",
#         "Department",
#         "Salary"
#     ])
#     writer.writerows([
#         [101, "Rahul", "IT", 40000],
#         [102, "Amit", "HR", 35000],
#         [103, "Priya", "Finance", 50000],
#         [104, "Neha", "IT", 45000],
#         [105, "Karan", "HR", 38000],
#         [106, "Rohit", "Finance", 55000],
#         [107, "Sneha", "IT", 60000],
#         [108, "Vijay", "HR", 42000],
#         [109, "Anjali", "Finance", 65000],
#         [110, "Arjun", "IT", 50000]
#     ])

# departments = {}

# with open("employees.csv", "r", newline="") as file:
#     reader = csv.DictReader(file)
#     for employee in reader:
#         department = employee["Department"]
#         salary = float(employee["Salary"])

#         if department not in departments:
#             departments[department] = {
#                 "count": 0,
#                 "total_salary": 0,
#                 "highest_salary": 0,
#                 "highest_employee": ""
#             }

#         data = departments[department]
#         data["count"] += 1
#         data["total_salary"] += salary

#         if salary > data["highest_salary"]:
#             data["highest_salary"] = salary
#             data["highest_employee"] = employee["Name"]

# print("\n========== DEPARTMENT REPORT ==========")
# for department, data in departments.items():
#     average_salary = (
#         data["total_salary"] / data["count"]
#     )

#     print("\nDepartment:", department)
#     print("Employee Count:", data["count"])
#     print("Average Salary:", round(average_salary, 2))
#     print("Highest Paid Employee:", data["highest_employee"])
#     print("Highest Salary:", data["highest_salary"])

# Exercise 12: Sales Report Generator

# Create a CSV file containing sales transactions.

# Columns:
# - Transaction ID
# - Product
# - Category
# - Quantity
# - Price
# Requirements:
# - Calculate total revenue.
# - Calculate revenue by category.
# - Find the most frequently sold product by quantity.
# - Generate a summary report.

# import csv

# # Create sales CSV
# with open("sales.csv", "w", newline="") as file:

#     writer = csv.writer(file)

#     writer.writerow([
#         "Transaction ID",
#         "Product",
#         "Category",
#         "Quantity",
#         "Price"
#     ])

#     writer.writerows([
#         [1, "Laptop", "Electronics", 5, 50000],
#         [2, "Mobile", "Electronics", 10, 20000],
#         [3, "Keyboard", "Accessories", 20, 1000],
#         [4, "Mouse", "Accessories", 30, 500],
#         [5, "Laptop", "Electronics", 3, 50000],
#         [6, "Monitor", "Electronics", 8, 10000],
#         [7, "Keyboard", "Accessories", 15, 1000],
#         [8, "Mouse", "Accessories", 10, 500]
#     ])


# total_revenue = 0

# category_revenue = {}

# product_quantity = {}


# # Read sales data
# with open("sales.csv", "r", newline="") as file:

#     reader = csv.DictReader(file)

#     for sale in reader:

#         product = sale["Product"]

#         category = sale["Category"]

#         quantity = int(sale["Quantity"])

#         price = float(sale["Price"])

#         revenue = quantity * price

#         # Calculate total revenue
#         total_revenue += revenue

#         # Calculate category revenue
#         category_revenue[category] = (
#             category_revenue.get(category, 0) + revenue
#         )

#         # Calculate product quantity
#         product_quantity[product] = (
#             product_quantity.get(product, 0) + quantity
#         )


# # Find most frequently sold product by quantity
# top_product = max(
#     product_quantity,
#     key=product_quantity.get
# )


# # Generate report
# print("\n========== SALES REPORT ==========")

# print("Total Revenue:", total_revenue)

# print("\nRevenue By Category:")

# for category, revenue in category_revenue.items():

#     print(category, ":", revenue)


# print("\nMost Sold Product:", top_product)

# print("Total Quantity:", product_quantity[top_product])

# print("==================================")

# Exercise 13: CSV Search Engine

# Build a CSV search program.

# Requirements:
# - Search by ID.
# - Search by name.
# - Search by category.
# - Support partial name matching.
# - Display all matching records.
# - Handle records that do not exist.
# Exercise 14: Large CSV File Processor

# Create a CSV file containing at least 10,000 records.

# Requirements:
# - Read records one at a time.
# - Avoid loading the entire file into memory.
# - Count records.
# - Calculate numeric totals.
# - Filter records based on conditions.
# - Display a summary.


# import csv

# # Create product CSV
# with open("products.csv", "w", newline="") as file:

#     writer = csv.writer(file)

#     writer.writerow(["ID", "Name", "Category", "Price"])

#     writer.writerows([
#         [101, "Laptop", "Electronics", 55000],
#         [102, "Mobile Phone", "Electronics", 25000],
#         [103, "Wireless Mouse", "Accessories", 800],
#         [104, "Keyboard", "Accessories", 1500],
#         [105, "Monitor", "Electronics", 12000],
#         [106, "Headphones", "Accessories", 2000],
#         [107, "Gaming Laptop", "Electronics", 75000],
#         [108, "Smart Watch", "Wearables", 5000]
#     ])


# # Search function
# def search_products():

#     print("\nSearch Options")

#     print("1. Search by ID")
#     print("2. Search by Name")
#     print("3. Search by Category")

#     choice = input("Enter choice: ").strip()

#     search_value = input("Enter search value: ").strip().lower()

#     results = []

#     with open("products.csv", "r", newline="") as file:

#         reader = csv.DictReader(file)

#         for product in reader:

#             if choice == "1":

#                 if product["ID"].lower() == search_value:
#                     results.append(product)

#             elif choice == "2":

#                 if search_value in product["Name"].lower():
#                     results.append(product)

#             elif choice == "3":

#                 if search_value in product["Category"].lower():
#                     results.append(product)

#             else:

#                 print("Invalid search option!")
#                 return


#     # Display results
#     if results:

#         print("\n========== SEARCH RESULTS ==========")

#         for product in results:

#             print("\nID:", product["ID"])

#             print("Name:", product["Name"])

#             print("Category:", product["Category"])

#             print("Price:", product["Price"])

#     else:

#         print("No matching products found!")


# # Run program
# search_products()


# Exercise 14: Large CSV File Processor
# Requirements:
# - Create at least 10,000 records.
# - Read one record at a time.
# - Avoid loading the complete file into memory.
# - Count records.
# - Calculate numeric totals.
# - Filter records.
# - Display summary.

# import csv

# # ==================================
# # 1. Generate 10,000 records
# # ==================================

# with open("large_sales.csv", "w", newline="") as file:

#     writer = csv.writer(file)

#     writer.writerow([
#         "ID",
#         "Product",
#         "Quantity",
#         "Price"
#     ])

#     for i in range(1, 10001):

#         writer.writerow([
#             i,
#             f"Product_{i}",
#             (i % 10) + 1,
#             (i % 100) + 100
#         ])


# print("10,000 records created!")


# # ==================================
# # 2. Process CSV one row at a time
# # ==================================

# total_records = 0

# total_quantity = 0

# total_revenue = 0

# filtered_records = 0


# with open("large_sales.csv", "r", newline="") as file:

#     reader = csv.DictReader(file)

#     for row in reader:

#         # Count records
#         total_records += 1

#         quantity = int(row["Quantity"])

#         price = float(row["Price"])

#         revenue = quantity * price

#         # Calculate totals
#         total_quantity += quantity

#         total_revenue += revenue

#         # Filter records
#         if revenue > 500:

#             filtered_records += 1


# # ==================================
# # 3. Display Summary
# # ==================================

# print("\n========== LARGE CSV REPORT ==========")

# print("Total Records:", total_records)

# print("Total Quantity:", total_quantity)

# print("Total Revenue:", total_revenue)

# print("Records With Revenue Above 500:", filtered_records)

# print("======================================")


# Exercise 15: Complete Student Database

# Build a student database using csv.DictReader() and csv.DictWriter().

# Requirements:
# - Add students.
# - Display all students.
# - Search students by ID.
# - Update student records.
# - Delete student records.
# - Calculate average marks.
# - Find the highest-scoring student.
# - Generate a student performance report.
# - Handle invalid inputs and file errors.


# import csv
# import os


# FILE_NAME = "students.csv"

# FIELDNAMES = ["ID", "Name", "Age", "City", "Marks"]


# # ==========================================
# # 1. Initialize CSV File
# # ==========================================

# def initialize_file():

#     if not os.path.exists(FILE_NAME):

#         with open(FILE_NAME, "w", newline="") as file:

#             writer = csv.DictWriter(
#                 file,
#                 fieldnames=FIELDNAMES
#             )

#             writer.writeheader()


# # ==========================================
# # 2. Read Student Records
# # ==========================================

# def load_students():

#     try:

#         with open(FILE_NAME, "r", newline="") as file:

#             reader = csv.DictReader(file)

#             return list(reader)

#     except FileNotFoundError:

#         print("Student file not found!")

#         return []


# # ==========================================
# # 3. Save Student Records
# # ==========================================

# def save_students(students):

#     with open(FILE_NAME, "w", newline="") as file:

#         writer = csv.DictWriter(
#             file,
#             fieldnames=FIELDNAMES
#         )

#         writer.writeheader()

#         writer.writerows(students)


# # ==========================================
# # 4. Add Student
# # ==========================================

# def add_student():

#     students = load_students()

#     student_id = input("Enter Student ID: ").strip()

#     # Check duplicate ID
#     for student in students:

#         if student["ID"] == student_id:

#             print("Student ID already exists!")

#             return

#     name = input("Enter Student Name: ").strip()

#     city = input("Enter City: ").strip()

#     try:

#         age = int(input("Enter Age: "))

#         marks = float(input("Enter Marks: "))

#         if not student_id or not name or not city:

#             print("ID, name and city cannot be empty!")

#             return

#         if age <= 0:

#             print("Age must be positive!")

#             return

#         if marks < 0 or marks > 100:

#             print("Marks must be between 0 and 100!")

#             return

#     except ValueError:

#         print("Please enter valid numeric values!")

#         return

#     new_student = {

#         "ID": student_id,

#         "Name": name,

#         "Age": age,

#         "City": city,

#         "Marks": marks
#     }

#     students.append(new_student)

#     save_students(students)

#     print("Student added successfully!")


# # ==========================================
# # 5. Display All Students
# # ==========================================

# def display_students():

#     students = load_students()

#     if not students:

#         print("No student records found!")

#         return

#     print("\n========== STUDENT RECORDS ==========")

#     for student in students:

#         print(
#             f"ID: {student['ID']} | "
#             f"Name: {student['Name']} | "
#             f"Age: {student['Age']} | "
#             f"City: {student['City']} | "
#             f"Marks: {student['Marks']}"
#         )

#     print("=====================================")


# # ==========================================
# # 6. Search Student
# # ==========================================

# def search_student():

#     student_id = input("Enter Student ID: ").strip()

#     students = load_students()

#     for student in students:

#         if student["ID"] == student_id:

#             print("\nStudent Found!")

#             for key, value in student.items():

#                 print(f"{key}: {value}")

#             return

#     print("Student not found!")


# # ==========================================
# # 7. Update Student
# # ==========================================

# def update_student():

#     student_id = input("Enter Student ID: ").strip()

#     students = load_students()

#     for student in students:

#         if student["ID"] == student_id:

#             print("\n1. Update Name")

#             print("2. Update Age")

#             print("3. Update City")

#             print("4. Update Marks")

#             choice = input("Enter choice: ").strip()

#             if choice == "1":

#                 name = input("Enter new name: ").strip()

#                 if not name:
#                     print("Name cannot be empty!")
#                     return

#                 student["Name"] = name

#             elif choice == "2":

#                 try:

#                     age = int(input("Enter new age: "))

#                     if age <= 0:
#                         print("Age must be positive!")
#                         return

#                     student["Age"] = age

#                 except ValueError:

#                     print("Invalid age!")

#                     return

#             elif choice == "3":

#                 city = input("Enter new city: ").strip()

#                 if not city:
#                     print("City cannot be empty!")
#                     return

#                 student["City"] = city

#             elif choice == "4":

#                 try:

#                     marks = float(input("Enter new marks: "))

#                     if marks < 0 or marks > 100:
#                         print("Marks must be between 0 and 100!")
#                         return

#                     student["Marks"] = marks

#                 except ValueError:

#                     print("Invalid marks!")

#                     return

#             else:

#                 print("Invalid choice!")

#                 return

#             save_students(students)

#             print("Student updated successfully!")

#             return

#     print("Student not found!")


# # ==========================================
# # 8. Delete Student
# # ==========================================

# def delete_student():

#     student_id = input("Enter Student ID: ").strip()

#     students = load_students()

#     updated_students = [

#         student for student in students

#         if student["ID"] != student_id

#     ]

#     if len(students) == len(updated_students):

#         print("Student not found!")

#         return

#     save_students(updated_students)

#     print("Student deleted successfully!")


# # ==========================================
# # 9. Calculate Average Marks
# # ==========================================

# def calculate_average():

#     students = load_students()

#     if not students:

#         print("No student records available!")

#         return

#     total_marks = sum(

#         float(student["Marks"])

#         for student in students

#     )

#     average = total_marks / len(students)

#     print("Average Marks:", round(average, 2))


# # ==========================================
# # 10. Find Highest Scoring Student
# # ==========================================

# def highest_student():

#     students = load_students()

#     if not students:

#         print("No student records available!")

#         return

#     highest = max(

#         students,

#         key=lambda student: float(student["Marks"])

#     )

#     print("\n========== TOP STUDENT ==========")

#     print("ID:", highest["ID"])

#     print("Name:", highest["Name"])

#     print("Marks:", highest["Marks"])

#     print("================================")


# # ==========================================
# # 11. Student Performance Report
# # ==========================================

# def performance_report():

#     students = load_students()

#     if not students:

#         print("No student records available!")

#         return

#     print("\n========== PERFORMANCE REPORT ==========")

#     for student in students:

#         marks = float(student["Marks"])

#         if marks >= 90:

#             grade = "A+"

#         elif marks >= 80:

#             grade = "A"

#         elif marks >= 70:

#             grade = "B"

#         elif marks >= 60:

#             grade = "C"

#         elif marks >= 50:

#             grade = "D"

#         else:

#             grade = "Fail"

#         print(
#             f"Name: {student['Name']} | "
#             f"Marks: {marks} | "
#             f"Grade: {grade}"
#         )

#     print("========================================")


# # ==========================================
# # 12. Main Menu
# # ==========================================

# def main():

#     initialize_file()

#     while True:

#         print("\n========== STUDENT DATABASE ==========")

#         print("1. Add Student")

#         print("2. Display Students")

#         print("3. Search Student")

#         print("4. Update Student")

#         print("5. Delete Student")

#         print("6. Calculate Average Marks")

#         print("7. Find Highest Scoring Student")

#         print("8. Student Performance Report")

#         print("9. Exit")

#         print("======================================")

#         choice = input("Enter your choice: ").strip()

#         if choice == "1":

#             add_student()

#         elif choice == "2":

#             display_students()

#         elif choice == "3":

#             search_student()

#         elif choice == "4":

#             update_student()

#         elif choice == "5":

#             delete_student()

#         elif choice == "6":

#             calculate_average()

#         elif choice == "7":

#             highest_student()

#         elif choice == "8":

#             performance_report()

#         elif choice == "9":

#             print("Thank you for using Student Database!")

#             break

#         else:

#             print("Invalid choice! Please try again.")


# # ==========================================
# # 13. Program Entry Point
# # ==========================================

# if __name__ == "__main__":

#     try:

#         main()

#     except OSError as error:

#         print("File operation error:", error)
