# EASY — Exercises 1–5

# 1. Import the datetime module and display the current date and time.

# import datetime
# current = datetime.datetime.now()
# print("Current Date and Time:", current)

# 2. Display only the current date using date.today().

# from datetime import date
# current = date.today()
# print("Today date :", current)

# 3. Display only the current time using datetime.now().time().

# from datetime import datetime
# current_time = datetime.now().time()
# print("Current Time:", current_time)

# 4. Create a specific date using date(2026, 12, 25).

# from datetime import date
# current = date(2026, 12, 25)
# print("Special Date :", current)

# 5. Display the current year, month, and day separately.

# from datetime import date
# today = date.today()
# print("Year:", today.year)
# print("Month:", today.month)
# print("Day:", today.day)


# MEDIUM — Exercises 6–10

# 6. Display the current date in DD-MM-YYYY format using strftime().

# from datetime import datetime
# today = datetime.now()
# formatDate = today.strftime("%d-%m-%Y")
# print("Formating Date :", formatDate)

# 7. Convert a string "15-08-2026" into a date using strptime().

# from datetime import datetime
# date_string = "15-08-2026"
# converted_date = datetime.strptime(
#     date_string, "%d-%m-%Y"
# ).date()
# print("Converted Date :", converted_date)

# 8. Calculate the difference between two dates using timedelta.

# from datetime import date
# date1 = date(2026, 12, 25)
# date2 = date(2026, 12, 13)
# difference = date1 - date2
# print("Differnce :", difference)
# print("Total Days :", difference.days)

# 9. Calculate the date after 100 days from today.

# from datetime import date,timedelta
# today = date.today()
# future_date = today + timedelta(days=100)
# print("Today's Date :", today)
# print("after 100 Days :", future_date)

# 10. Calculate a person's age using their date of birth.

# from datetime import date
# dob = date(2005, 8, 15)
# today = date.today()
# age = today.year - dob.year
# if (today.month, today.day) < (dob.month, dob.day):
#     age -= 1
# print("Date of Birth :", dob)
# print("Current Date :", today)
# print("Age :", age)

# ADVANCED — Exercises 11–15

# 11. Create an employee joining-date system and calculate years of experience.

# from datetime import date

# class Employee:
#     def __init__(self, name, joining_date):
#         self.name = name
#         self.joining_date = joining_date
        
#     def calculate_experience(self):
#         today = date.today()
#         years = today.year - self.joining_date.year
        
#         if (today.month, today.day) < (
#             self.joining_date.month,
#             self.joining_date.day
#         ):
#             years -= 1
#         return years


# 12. Create a countdown program that calculates days remaining until a given date.

# from datetime import date

# def countdown(traget_date):
#     today = date.today()
#     difference = traget_date - today
    
#     if difference.days > 0:
#         print("Days Remaining :", difference.days)
#     elif difference.days == 0:
#         print("The event is today!")
#     else:
#         print("The event has already passed.")
        
# target_date = date(2027, 1, 1)
# countdown(target_date)

# 13. Create a library book-return system that calculates late fees based on return dates.

# from datetime import date, timedelta

# class Library:
    
#     def __init__(self, issue_date):
#         self. issue_date = issue_date
#         self.borrowing_days = 14
#         self.fine_per_day = 5
    
#     def calculate_due_date(self):
#         return self.issue_date + timedelta(
#             days=self.borrowing_days
#         )
        
#     def calculate_fine(self, return_date):
#         due_date = self.calculate_due_date()
#         late_days = (return_date - due_date).days
        
#         if late_days > 0:
#             return late_days * self.fine_per_day
#         return 0
    
#     def display_details(self, return_date):
#         due_date = self.calculate_due_date()
#         fine = self.calculate_fine(return_date)
        
#         print("Issue Date:", self.issue_date)
#         print("Due Date:", due_date)
#         print("Return Date:", return_date)
#         print("Late Fee: Rs.", fine)   
        
# library = Library(date(2026, 12, 1))
# library.display_details(date(2026, 12, 20))    

# 14. Create an attendance system that records employee login and logout times and calculates working hours.

# from datetime import datetime, timedelta

# class Attendence:

#     def __init__(self, employee_name):
#         self.employee_name = employee_name
#         self.login_time = None
#         self.logout_time = None

#     def login(self):
#         self.login_time = datetime.now()
#         print("Employee logged in :", self.login_time)

#     def logout(self):
#         self.logout_time = datetime.now()
#         print("Employee logged out :", self.logout_time)

#     def calculate_working_hours(self):
#         if self.login_time is None or self.logout_time is None:
#             print("Login and logout records are required")
#             return

#         duration = self.logout_time - self.login_time
#         hours = duration.total_seconds() / 3600
#         print("working Hours :", round(hours, 2))

# attendance = Attendence("Rahul")
# attendance.login()
# attendance.logout_time = attendance.login_time + timedelta(hours=8)
# print("Employee:", attendance.employee_name)
# attendance.calculate_working_hours()

# 15. Create a hotel booking system that accepts check-in and check-out dates and calculates the total number of nights and booking amount.

# from datetime import date

# class HotelBooking:

#     def __init__(self, customer, check_in, check_out, price_per_night):
#         self.customer = customer
#         self.check_in = check_in
#         self.check_out = check_out
#         self.price_per_night = price_per_night

#     def calculate_nights(self):
#         difference = self.check_out - self.check_in
#         return difference.days

#     def calculate_amount(self):
#         nights = self.calculate_nights()
#         return nights * self.price_per_night

#     def display_booking(self):
#         nights = self.calculate_nights()
#         amount = self.calculate_amount()

#         print("Customer:", self.customer)
#         print("Check-in:", self.check_in)
#         print("Check-out:", self.check_out)
#         print("Total Nights:", nights)
#         print("Price Per Night:", self.price_per_night)
#         print("Total Amount: Rs.", amount)

# booking = HotelBooking(
#     "Rahul",
#     date(2026, 12, 20),
#     date(2026, 12, 25),
#     2000
# )

# if booking.check_out > booking.check_in:
#     booking.display_booking()
# else:
#     print("Invalid booking dates")