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

from datetime import date

class Employee:
    def __init__(self, name, joining_date):
        self.name = name
        self.joining_date = joining_date
        
    def calculate_experience(self):
        today = date.today()
        years = today.year - self.joining_date.year
        
        if (today.month, today.day) < (
            self.joining_date.month,
            self.joining_date.day
        ):
            years -= 1
        return years


# 12. Create a countdown program that calculates days remaining until a given date.

# 13. Create a library book-return system that calculates late fees based on return dates.

# 14. Create an attendance system that records employee login and logout times and calculates working hours.

# 15. Create a hotel booking system that accepts check-in and check-out dates and calculates the total number of nights and booking amount.
