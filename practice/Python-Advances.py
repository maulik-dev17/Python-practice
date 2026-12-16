# 🔹 Dataset 1: Users
# from functools import reduce

# users = [
#     {"id": 1, "name": "Harsh", "age": 22, "isActive": True, "salary": 30000},
#     {"id": 2, "name": "Riya", "age": 28, "isActive": False, "salary": 50000},
#     {"id": 3, "name": "Amit", "age": 19, "isActive": True, "salary": 20000},
#     {"id": 4, "name": "Neha", "age": 32, "isActive": True, "salary": 70000},
#     {"id": 5, "name": "Raj", "age": 25, "isActive": False, "salary": 40000},
# ]
# # Questions (1–7)
# # Get all active users using filter.

# u1 = list(filter(lambda u: u["isActive"], users))

# # Get names of all users using map.

# u2 = list(map(lambda u: u["name"], users))

# # Get users whose age is greater than 25.

# u3 = list(filter(lambda u: u["age"] > 25, users))

# # Create a new array with user names in uppercase.

# u4 = list(map(lambda u: u["name"].upper(), users))

# # Calculate total salary of all users using reduce.

# u5 = reduce(lambda total, u: total + u["salary"], users, 0)

# # Find average age of users.

# u6 = reduce(lambda total, u: total + u["age"], users, 0) / len(users)

# # Get names of active users only.

# u7 = list(map(lambda u: u["name"], filter(lambda u: u["isActive"], users)))

# print("Active Users:", u1)
# print("User Names:", u2)
# print("Users Age > 25:", u3)
# print("User Names Uppercase:", u4)
# print("Total Salary:", u5)
# print("Average Age:", u6)
# print("Active User Names:", u7)

# 🔹 Dataset 2: Products
# products = [
#   { "id": 1, "name": "Laptop", "price": 80000, "category": "Electronics" },
#   { "id": 2, "name": "Phone", "price": 30000, "category": "Electronics" },
#   { "id": 3, "name": "Shirt", "price": 2000, "category": "Clothing" },
#   { "id": 4, "name": "Shoes", "price": 5000, "category": "Footwear" },
#   { "id": 5, "name": "Watch", "price": 10000, "category": "Accessories" }
# ]
# # Questions (8–14)
# # Get all products with price greater than 10,000.

# p1 = list(filter(lambda p: p["price"] > 10000, products))

# # Extract only product names.

# p2 = list(map(lambda p: p["name"], products))

# # Apply 10% discount to all product prices.

# p3 = list(map(lambda p : {**p, "price" : p["price"] * 0.9}, products))

# # Calculate total price of all products.

# p4 = reduce(lambda total, p: total + p["price"], products, 0)

# # Get only "Electronics" category products.

# p5 = list(filter(lambda p: p["category"] == "Electronics", products))

# # Create array of {name, price} only.

# p6 = list(map(lambda p: {"name": p["name"], "price": p["price"]}, products))

# # Find the most expensive product using reduce.

# p7 = reduce(lambda max_p, p: p if p["price"] > max_p["price"] else max_p, products)

# print("Products with Price > 10,000:", p1)
# print("Product Names:", p2)
# print("Products with 10% Discount:", p3)
# print("Total Price of Products:", p4)   
# print("Electronics Products:", p5)
# print("Products with Name and Price:", p6)
# print("Most Expensive Product:", p7)

# Dataset 3: Orders
# orders = [
#   { "id": 1, "userId": 1, "amount": 500, "status": "completed" },
#   { "id": 2, "userId": 2, "amount": 1500, "status": "pending" },
#   { "id": 3, "userId": 1, "amount": 2000, "status": "completed" },
#   { "id": 4, "userId": 3, "amount": 800, "status": "completed" },
#   { "id": 5, "userId": 2, "amount": 1200, "status": "pending" }
# ]
# # Questions (15–20)
# # 15. Completed orders
# o15 = list(filter(lambda o: o["status"] == "completed", orders))

# # 16. Revenue from completed orders
# o16 = reduce(
#     lambda total, o: total + o["amount"],
#     filter(lambda o: o["status"] == "completed", orders),
#     0,
# )

# # 17. All order amounts
# o17 = list(map(lambda o: o["amount"], orders))

# # 18. Count pending orders
# o18 = reduce(lambda count, o: count + (o["status"] == "pending"), orders, 0)

# # 19. Group orders by userId
# def add_order_to_user(groups, order):
#     groups.setdefault(order["userId"], []).append(order)
#     return groups

# o19 = reduce(add_order_to_user, orders, {})

# # 20. User who spent the most (total across their orders)
# user_totals = reduce(
#     lambda totals, o: {
#         **totals,
#         o["userId"]: totals.get(o["userId"], 0) + o["amount"],
#     },
#     orders,
#     {},
# )
# o20 = max(user_totals.items(), key=lambda item: item[1])

# from functools import reduce

# customers = [
#     {"id": 1, "name": "Harsh", "city": "Ahmedabad", "age": 22},
#     {"id": 2, "name": "Riya", "city": "Mumbai", "age": 28},
#     {"id": 3, "name": "Amit", "city": "Delhi", "age": 19},
#     {"id": 4, "name": "Neha", "city": "Ahmedabad", "age": 32}
# ]

# orders = [
#     {"id": 101, "customer_id": 1, "total": 1200, "status": "completed"},
#     {"id": 102, "customer_id": 2, "total": 5000, "status": "pending"},
#     {"id": 103, "customer_id": 1, "total": 800, "status": "completed"},
#     {"id": 104, "customer_id": 3, "total": 1500, "status": "completed"},
#     {"id": 105, "customer_id": 4, "total": 7000, "status": "completed"}
# ]

# products = [
#     {"id": 1, "name": "Laptop", "price": 80000, "stock": 5},
#     {"id": 2, "name": "Phone", "price": 30000, "stock": 0},
#     {"id": 3, "name": "Shoes", "price": 5000, "stock": 10},
#     {"id": 4, "name": "Watch", "price": 10000, "stock": 3}
# ]

# 🔹 Filter (1–6)
# Get customers from Ahmedabad.

# c1 = list(filter(lambda c: c["city"]== "Ahmedabad", customers))
# print(c1)

# Get customers older than 21 AND from Mumbai or Delhi.

# c2 = list(filter(lambda c: c["age"] > 21 and c["city"] in ["Mumbai", "Delhi"], customers))
# print(c2)

# Get completed orders with total > 1000.

# o1 = list(filter(lambda o: o["status"] == "completed" and o["total"] > 1000, orders))
# print(o1)

# Get products that are out of stock.

# p1 = list(filter(lambda p: p["stock"] == 0, products))
# print(p1)

# Get products with stock less than 5.

# p2 = list(filter(lambda p : p["stock"] < 5, products))
# print(p2)

# Get customers who have placed at least one order.

# c3 = list(filter(lambda c : any(o["customer_id"] == c["id"] for o in orders), customers))
# print(c3)

# Get all customer names in uppercase.

# c4 = list(map(lambda c : c["name"].upper(), customers))
# print(c4)

# Convert products into format: "Laptop - ₹80000".

# p3 = list(map(lambda p : f"{p['name']} - ₹{p['price']}", products))
# print(p3)

# Add GST (18%) to each product price.

# p4 = list(map(lambda p : {**p, "price": round(p["price"] * 1.18, 2)}, products))
# print(p4)

# Convert orders into {id, status} only.

# o2 = list(map(lambda o : {"id": o["id"], "status": o["status"]}, orders))
# print(o2)

# Add new key is_expensive (price > 20000) to each product.

# p5 = list(map(lambda p : {**p, "is_expensive" : p["price"]}, products))
# print(p5)

# Calculate total revenue from completed orders.

# o3 = reduce(lambda total, o: total + o["total"], filter(lambda o: o["status"] == "completed", orders), 0)
# print(o3)

# Count number of orders per status.

# o4 = reduce(lambda counts, o : {**counts, o["status"]: counts.get(o["status"], 0) + 1}, orders, {})
# print(o4)

# Find highest order value.

# o5 = reduce(lambda max_order, o: o if o["total"] > max_order["total"] else max_order, orders, {"total": 0})
# print(o5)

# Calculate total stock of all products.

# p6 = reduce(lambda total, p: total + p["stock"], products, 0)
# print(p6)

# Find average product price.

# p7 = reduce(lambda total, p: total + p["price"], products, 0) / len(products)
# print(p7)

# Get names of customers who made completed orders.

# o6 = list(map(lambda c : c["name"], filter(lambda c : any(o["customer_id"] == c["id"] and o["status"] == "completed" for o in orders), customers)))
# print(o6)

# Calculate total spending per customer.

# c5 = reduce(lambda totals, o: {**totals, o["customer_id"]: totals.get(o["customer_id"], 0) + o["total"]}, orders, {})
# print(c5)

# Find the customer who spent the most.

# c6 = reduce(lambda max_c, c: c if c5.get(c["id"], 0) > c5.get(max_c["id"], 0) else max_c, customers, {"id": None})
# print(c6)

# Get total revenue generated from Ahmedabad customers only.

# c7 = set(map(lambda c : c["id"], filter(lambda c: c["city"] == "Ahmedabad", customers)))
# print(c7)

# PYTHON ADVANCED PRACTICE QUESTIONS
# FILTER(), MAP() AND REDUCE()
# =================================

# DATASET
# =======

# students = [
#     {"id": 101, "name": "Aarav", "age": 21, "course": "Python", "marks": 85, "attendance": 92, "fees_paid": 45000},
#     {"id": 102, "name": "Diya", "age": 20, "course": "Java", "marks": 72, "attendance": 88, "fees_paid": 40000},
#     {"id": 103, "name": "Rohan", "age": 22, "course": "Python", "marks": 91, "attendance": 96, "fees_paid": 45000},
#     {"id": 104, "name": "Meera", "age": 19, "course": "Data Science", "marks": 67, "attendance": 81, "fees_paid": 50000},
#     {"id": 105, "name": "Kabir", "age": 23, "course": "Python", "marks": 78, "attendance": 89, "fees_paid": 45000},
#     {"id": 106, "name": "Anaya", "age": 21, "course": "Data Science", "marks": 95, "attendance": 98, "fees_paid": 50000},
#     {"id": 107, "name": "Vivaan", "age": 20, "course": "Java", "marks": 64, "attendance": 76, "fees_paid": 40000},
#     {"id": 108, "name": "Ishita", "age": 22, "course": "Python", "marks": 88, "attendance": 94, "fees_paid": 45000}
# ]


# IMPORTANT
# =========

# 1. Use filter(), map() and reduce() wherever specified.
# 2. For reduce(), import reduce from functools.
# 3. Do not use normal for loops for Questions 31-50.
# 4. Use lambda functions where appropriate.
# 5. Work with the dictionary dataset given above.


# SECTION 1: FILTER()
# ===================

# 1. Use filter() to find all students who scored more than 80 marks.

# s1 = list(filter(lambda s: s["marks"] > 80, students))
# print("Students with marks > 80:", s1)

# 2. Use filter() to find students whose attendance is greater than or equal to 90.

# s2 = list(filter(lambda s: s["attendance"] >= 90, students))
# print("studnets with attendance >= 90:", s2)

# 3. Use filter() to find students enrolled in "Python".

# s3 = list(filter(lambda s: s["course"] == "Python", students))
# print("students enrolled in Python:", s3)

# 4. Use filter() to find students who are enrolled in Python and scored more than 85.

# s4= list(filter(lambda s: s["course"] == "Python" and s["marks"] > 85, students))
# print("students enrolled in Python and scored more than 85:", s4)

# 5. Use filter() to find students whose age is greater than 20 and attendance is below 90.

# s5 = list(filter(lambda s: s["age"] > 20 and s["attendance"] < 90, students))
# print("students whose age is greater than 20 and attendance is below 90:", s5)

# 6. Use filter() to find students who satisfy all of the following conditions:
#    - marks >= 75
#    - attendance >= 85
#    - fees_paid >= 45000

# s6 = list(filter(lambda s: s["marks"] >= 75 and s["attendance"] >= 85 and s["fees_paid"] >= 45000, students))
# print("students who satisfy all of the following conditions:", s6)

# 7. Use filter() to find students whose name starts with "A" or "I".

# s7 = list(filter(lambda s: s["name"].startswith("A") or s["name"].startswith("I"), students))
# print("students whose name starts with 'A' or 'I':",s7)
      
# 8. Use filter() to find students who are not enrolled in Java.

# s8 = list(filter(lambda s: s["course"] != "Java", students))
# print("students who are not enrolled in Java:", s8)

# 9. Use filter() to find students whose marks are between 70 and 90.

# s9 = list(filter(lambda s: 70 <= s["marks"] <= 90, students))
# print("students whose marks are between 70 and 90:", s9)

# 10. Use filter() to find students who satisfy either of these conditions:
#     - marks >= 90
#     - attendance >= 95

# s10 = list(filter(lambda s: s["marks"] >= 90 or s["attendance"] >= 95, students))
# print("students who satisfy either of these conditions:", s10)

# 11. Use filter() to find students who have paid exactly 45000 fees and have attendance above 90.

# s11 = list(filter(lambda s: s["fees_paid"] == 45000 and s["attendance"] >= 90, students))
# print("students who have paid exactly 45000 fees and have attendance above 90:", s11)

# 12. Use filter() to find students whose marks are lower than their attendance.

# s12 = list(filter(lambda s : s["marks"] <= s["attendance"], students))
# print("students whose marks are lower than their attendance:", s12)

# SECTION 2: MAP()
# ================

# 13. Use map() to create a list containing only the names of all students.

# s13 = list(map(lambda s: s["name"],students))
# print("Names of all students:", s13)

# 14. Use map() to create a list containing each student's name and marks in this format:

#     Aarav - 85
#     Diya - 72
#     Rohan - 91

# s14 = list(map(lambda s: f"{s['name']} - {s['marks']}", students))
# print("Student names and marks:", s14)

# 15. Use map() to create a new list containing the marks of every student increased by 5.

# s15 = list(map(lambda s: {**s, "marks" : s["marks"] + 5}, students))
# print("Marks of every student increased by 5:", s15)

# 16. Use map() to calculate the percentage for every student assuming marks are out of 100.

# s16 = list(map(lambda s: {**s, "percentage": s["marks"]}, students))
# print("Percentage for every student:", s16)

# 17. Use map() to create a new dictionary for every student containing only:

#     {
#         "name": ...,
#         "course": ...,
#         "marks": ...
#     }

# s17 = list(map(lambda s: {"name": s["name"], "course": s["course"], "marks": s["marks"]}, students))
# print("New dictionary for every student:", s17)

# 18. Use map() to add a "result" field to every student.

#     Conditions:
#     - marks >= 50  -> Pass
#     - marks < 50   -> Fail

# s18 = list(map(lambda s: {**s, "result" : "pass" if s["marks"] >= 50 else "fail"}, students))
# print("Students with result field added:", s18)

# 19. Use map() to create a new dictionary containing:

#     {
#         "name": student_name,
#         "age": student_age,
#         "experience_category": ...
#     }

#     Classify age as:
#     - age < 21  -> Young
#     - age >= 21 -> Adult

# s19 = list(map(lambda s: {"name": s["name"], "age": s["age"], "experience_category": "Young" if s["age"] < 21 else "Adult"}, students))
# print("New dictionary for every student:", s19)

# 20. Use map() to calculate the remaining fees for each student.

#     Total course fees:

#     Python       -> 50000
#     Java         -> 45000
#     Data Science -> 60000

# s20 = list(map(lambda s: {**s, "remaining fees" : 50000 - s["fees_paid"] if s["course"] == "Python" else 45000 - s["fees_paid"] if s["course"] == "Java" else 60000 - s["fees_paid"]}, students))
# print("Remaining fees for each student:", s20)

# 21. Use map() to create a new dictionary containing each student's name
#     and calculated performance score.

#     performance_score = marks * 0.7 + attendance * 0.3

# s21 = list(map(lambda s: {"name": s["name"], "performance_score": s["marks"] * 0.7 + s["attendance"] * 0.3}, students))
# print("New dictionary for every student with performance score:", s21)

# 22. Use map() to convert every student's record into:

#     {
#         "id": ...,
#         "name": ...,
#         "grade": ...
#     }

#     Grade conditions:

#     marks >= 90 -> A
#     marks >= 80 -> B
#     marks >= 70 -> C
#     marks >= 60 -> D
#     marks < 60  -> F

# s22 = list(map(lambda s: {"id": s["id"], "name": s["name"], "grade": "A" if s["marks"] >= 90 else "B" if s["marks"] >= 80 else "C" if s["marks"] >= 70 else "D" if s["marks"] >= 60 else "F"}, students))
# print("New dictionary for every student with grade:", s22)


# SECTION 3: REDUCE()
# ===================

# Use:

#     from functools import reduce


# 23. Use reduce() to calculate the total marks of all students.

# s23 = reduce(lambda total, s: total + s["marks"], students, 0)
# print("Total marks of all students:", s23)

# 24. Use reduce() to calculate the total fees paid by all students.

# s24 = reduce(lambda total, s: total + s["fees_paid"], students, 0)
# print("Total fees paid by all students:", s24)

# 25. Use reduce() to find the student with the highest marks.

# s25 = reduce(lambda max_s, s: s if s["marks"] > max_s["marks"] else max_s, students)
# print("Student with the highest marks:", s25)

# 26. Use reduce() to find the student with the lowest attendance.

# s26 = reduce(lambda min_s, s: s if s["attendance"] < min_s["attendance"] else min_s, students)
# print("Student with the lowest attendance:", s26)

# 27. Use reduce() to calculate the average marks of all students.

# s27 = reduce(lambda total, s: total + s["marks"], students, 0)/len(students)
# print("Average marks of all students:", s27)

# 28. Use reduce() to count the number of students whose marks are greater than 80.

# s28 = reduce(lambda count, s: count + (s["marks"] > 80), students, 0)
# print("Number of students whose marks are greater than 80:", s28)

# 29. Use reduce() to count the number of Python students.

# s29 = reduce(lambda count, s: count + (s["course"] == "Python"), students, 0)
# print("Number of Python students:", s29)

# 30. Use reduce() to find the student with the highest performance score.

#     performance_score = marks * 0.7 + attendance * 0.3

# s30 = reduce(lambda max_s, s: s if (s["marks"] * 0.7 + s["attendance"] * 0.3) > (max_s["marks"] * 0.7 + max_s["attendance"] * 0.3) else max_s, students)
# print("Student with the highest performance score:", s30)


# SECTION 4: FILTER() + MAP() + REDUCE()
# =======================================

# 31. Use filter(), map() and reduce() to calculate the total marks
#     of Python students only.

# s31 = reduce(lambda total, s: total + s["marks"], filter(lambda s: s["course"] == "Python", students), 0)
# print("Total marks of Python students:", s31)

# 32. Find the average marks of students whose attendance is at least 90
#     using filter(), map() and reduce().

# s32 = reduce(lambda total, s: total + s["marks"], filter(lambda s: s["attendance"] >= 90, students), 0) / len(list(filter(lambda s: s["attendance"] >= 90, students)))
# print("Average marks of students whose attendance is at least 90:", s32)

# 33. Find the total fees paid by students who scored more than 80.

# s33 = reduce(lambda total, s: total + s["fees_paid"], filter(lambda s: s["marks"] > 80, students), 0)
# print("Total fees paid by students who scored more than 80:", s33)

# 34. Find the highest marks among students whose attendance is greater than 90.

# s34 = reduce(lambda max_s, s: s if s["marks"] > max_s["marks"] else max_s, filter(lambda s: s["attendance"] > 90, students))
# print("Highest marks among students whose attendance is greater than 90:", s34["marks"])

# 35. Find the average performance score of Python students.

#     performance_score = marks * 0.7 + attendance * 0.3

# s35 = reduce(lambda total, s: total + (s["marks"] * 0.7 + s["attendance"] * 0.3), filter(lambda s: s["course"] == "Python", students), 0) / len(list(filter(lambda s: s["course"] == "Python", students)))
# print("Average performance score of Python students:", s35)

# 36. Find the total fees paid by students who passed.

#     Passing marks = 50

# s36 = reduce(lambda total, s: total + s["fees_paid"], filter(lambda s: s["marks"] >= 50, students), 0)
# print("Total fees paid by students who passed:", s36)

# 37. Find the highest marks among students who are older than 20.

# s37 = reduce(lambda max_s, s: s if s["marks"] > max_s["marks"] else max_s, filter(lambda s: s["age"] > 20, students))
# print("Highest marks among students who are older than 20:", s37["marks"])

# 38. Find the total marks of students whose course is not Java.

# s38 = reduce(lambda total, s: total + s["marks"], filter(lambda s: s["course"] != "Java", students), 0)
# print("Total marks of students whose course is not Java:", s38)

# 39. Find the average attendance of students who scored at least 80.

# s39 = reduce(lambda total, s: total + s["attendance"], filter(lambda s: s["marks"] >= 80, students), 0) / len(list(filter(lambda s: s["marks"] >= 80, students)))
# print("Average attendance of students who scored at least 80:", s39)

# 40. Find the student who has the highest marks among students
#     with attendance >= 90.

# s40 = reduce(lambda max_s, s: s if s["marks"] > max_s["marks"] else max_s, filter(lambda s: s["attendance"] >= 90, students))
# print("Student with the highest marks among students with attendance >= 90:", s40["name"])


# SECTION 5: ADVANCED CHALLENGE QUESTIONS
# =======================================

# 41. Use filter() to select students with marks >= 75.

#     Then use map() to calculate their performance score.

#     Finally, use reduce() to find the highest performance score.

# s41 = reduce(
#     lambda max_score, score: score if score > max_score else max_score,
#     map(
#         lambda s: s["marks"] * 0.7 + s["attendance"] * 0.3,
#         filter(lambda s: s["marks"] >= 75, students)
#     ),
#     0
# )
# print("Highest performance score among students with marks >= 75:", s41)

# 42. Find the total fees paid by Python students who scored above
#     the average marks of all students.

# s42 = reduce(
#     lambda total, s: total + s["fees_paid"],
#     filter(lambda s: s["course"] == "Python" and s["marks"] > (reduce(lambda total, s: total + s["marks"], students, 0) / len(students)), students),
#     0
# )
# print("Total fees paid by Python students who scored above the average marks of all students:", s42)

# 43. Find the student with the highest marks among students whose
#     attendance is above the average attendance of all students.

# s43 = reduce(
#     lambda max_s, s: s if s["marks"] > max_s["marks"] else max_s, 
#     filter(lambda s: s["attendance"] > (reduce(lambda total, s: total + s["attendance"], students, 0) / len(students)), students)
# )
# print("Student with the highest marks among students whose attendance is above the average attendance:", s43["name"])

# 44. Calculate the total of:

#     marks * attendance

#     for students whose marks are greater than 75.

# s44 = reduce(
#     lambda total, s: total + (s["marks"] * s["attendance"]),
#     filter(lambda s: s["marks"] > 75, students),
#     0
# )
# print("Total of marks * attendance for students whose marks are greater than 75:", s44)

# 45. Use filter() to find students who:
#     - scored >= 80
#     - attendance >= 90

#     Then use map() to get their names.

#     Finally, use reduce() to concatenate their names into one
#     comma-separated string.

# s45 = reduce(
#     lambda names, name: names + ", " + name if names else name,
#     map(
#         lambda s: s["name"],
#         filter(lambda s: s["marks"] >= 80 and s["attendance"] >= 90, students)
#     ),
#     ""
# )
# print("Names of students who scored >= 80 and attendance >= 90:", s45)

# 46. Find the total fees paid by students whose performance score
#     is greater than 80.

#     performance_score = marks * 0.7 + attendance * 0.3

# s46 = reduce(
#     lambda total, s: total + s["fees_paid"],
#     filter(lambda s: (s["marks"] * 0.7 + s["attendance"] * 0.3) > 80, students),
#     0
# )
# print("Total fees paid by students with performance score > 80:", s46)

# 47. Find the student with the highest ratio:

#     marks / attendance

#     Use filter(), map() and reduce().

# s47 = reduce(
#     lambda max_s, s: s if (s["marks"] / s["attendance"]) > (max_s["marks"] / max_s["attendance"]) else max_s,
#     filter(lambda s: s["attendance"] > 0, students)
# )
# print("Student with the highest marks/attendance ratio:", s47["name"])

# 48. Calculate the average marks of students after performing
#     the following operations:

#     Step 1:
#     Filter students whose attendance >= 85.

#     Step 2:
#     Increase their marks by 5 using map().

#     Step 3:
#     Calculate the average using reduce().

# s48 = reduce(
#     lambda total, s: total + s["marks"],
#     map(
#         lambda s: {**s, "marks": s["marks"] + 5},
#         filter(lambda s: s["attendance"] >= 85, students)
#     ),
#     0
# ) / len(list(filter(lambda s: s["attendance"] >= 85, students)))

# print("Average marks:", s48)

# 49. Filter students who scored at least 80.

#     Then use map() to create dictionaries containing only:

#     {
#         "name": ...,
#         "performance_score": ...
#     }

#     Finally, use reduce() to find the student with the highest
#     performance score.

# s49 = reduce(
#     lambda max_s, s:
#         s if s["performance_score"] > max_s["performance_score"]
#         else max_s,

#     map(
#         lambda s: {
#             "name": s["name"],
#             "performance_score": s["marks"] * 0.7 + s["attendance"] * 0.3
#         },
#         filter(lambda s: s["marks"] >= 80, students)
#     )
# )

# print("Student with the highest performance score among those who scored at least 80:", s49)

# 50. FINAL CHALLENGE

#     Build a solution using filter(), map() and reduce() to find
#     the name of the student with the highest performance score.

#     Conditions:

#     - Course must be Python OR Data Science
#     - attendance >= 85
#     - marks >= 75

#     Performance score:

#     performance_score = marks * 0.7 + attendance * 0.3

# s50 = reduce(lambda max_s, s: s if (s["marks"] * 0.7 + s["attendance"] * 0.3) > (max_s["marks"] * 0.7 + max_s["attendance"] * 0.3) else max_s, filter(lambda s: s["course"] in ["Python", "Data Science"] and s["attendance"] >= 85 and s["marks"] >= 75, students))
# print("Name of the student with the highest performance score:", s50["name"])


# RESTRICTIONS FOR QUESTIONS 31-50
# ================================

# 1. Do not use normal for loops.
# 2. Use filter() for filtering records.
# 3. Use map() for transformation.
# 4. Use reduce() for aggregation or finding results.
# 5. Use lambda functions where appropriate.
# 6. Do not manually calculate the final result.
# 7. Write readable Python code.