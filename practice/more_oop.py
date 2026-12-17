# 1. Import the datetime module and print the current date and time.
# import datetime

# now = datetime.datetime.now()
# print(now)

# 2. Create a datetime object for:
#    15 August 2025, 10:30:45 AM.
# from datetime import datetime

# dt = (datetime(2025, 8, 15, 10, 30, 45))
# print(dt)

# 3. Print only the current date using datetime.
# from datetime import datetime

# current_time = datetime.now().time()
# print(current_time)

# 4. Print only the current time using datetime.
# from datetime import datetime

# current_time = datetime.now().time()
# print(current_time)

# 5. Extract and print the year from the current datetime.
# from datetime import datetime

# current = datetime.now()
# print(current.year)

# 6. Extract and print the month from the current datetime.
# from datetime import datetime

# current = datetime.now()
# print(current.month)

# 7. Extract and print the day from the current datetime.
# from datetime import datetime

# current = datetime.now()
# print(current.day)

# 8. Extract and print hour, minute, and second separately.
# from datetime import datetime

# current = datetime.now()
# print("Hours :", current.hour)
# print("Minutes :", current.minute)
# print("second :", current.second)

# 9. Create a date object for your birth date and print it.
# from datetime import date

# birth_day = date(2003, 2, 17)
# print("Birthday :", birth_day)

# 10. Create a time object representing 08:45:30.
# from datetime import time

# t = time(8, 45, 30)
# print(t)

# 11. Find the weekday number of today's date.
# from datetime import date

# today = date.today()
# print(today.weekday())

# 12. Find the name of the current day using strftime().
# from datetime import datetime

# now =  datetime.now()
# print(now.strftime("%B"))

# 13. Display the current date in the format:
#     DD-MM-YYYY
# from datetime import datetime

# now = datetime.now()
# print(now.strftime("%d-%M-%Y"))

# 14. Display the current date in the format:
#     YYYY/MM/DD
# from datetime import datetime

# now = datetime.now()
# print(now.strftime("%Y-%M-%d"))

# 15. Display the current time in the format:
#     HH:MM:SS
# from datetime import datetime

# now = datetime.now()
# print(now.strftime("%H:%M:%S"))

# 16. Convert the string "2025-12-25" into a date object.
# from datetime import date

# date_string = "2025-12-25"
# converted_date = date.fromisoformat(date_string)

# print(converted_date)
# print(type(converted_date))

# 17. Convert the string "15-08-2025 10:30:45" into a datetime object.
# from datetime import datetime

# date_string = "15-08-2025 10:30:45"

# converted_datetime = datetime.strptime(
#     date_string, "%d-%m-%Y %H:%M:%S"
# )
# print(converted_datetime)

# 18. Convert a datetime object into the string format:
#     "25 December 2025"
# from datetime import datetime

# dt = datetime(2025, 12, 25)
# result = dt.strftime("%d %B %Y")
# print(result)

# 19. Find the difference in days between:
#     01-01-2025 and 01-02-2025
# from datetime import datetime

# date1 = datetime.strptime("01-01-2025", "%d-%m-%Y")
# date2 = datetime.strptime("01-02-2025", "%d-%m-%Y")

# difference = date2 - date1

# print("Difference:", difference.days, "days")

# 20. Calculate your age in days using your birth date.
# from datetime import date

# birth_day = date(2000, 5, 12)
# today = date.today()
# age = (today - birth_day).days
# print("Your age in days :", age)

# 21. Add 10 days to today's date.
# from datetime import date, timedelta

# today = date.today()
# new_date = today + timedelta(days=10)
# print(new_date)

# 22. Subtract 30 days from today's date.
# from datetime import date, timedelta

# today = date.today()
# new_date = today - timedelta(days=10)
# print(new_date)

# 23. Add 5 hours to the current datetime.
# from datetime import datetime, timedelta

# now = datetime.now()
# new_datetime = now + timedelta(hours=5)
# print(new_datetime)

# 24. Add 2 weeks to the current date.
# from datetime import datetime, timedelta

# now = datetime.now()
# new_datetime = now + timedelta(weeks=2)
# print(new_datetime)

# 25. Find the date after 100 days from today.
# from datetime import date, timedelta

# today = date.today()
# future_date = today + timedelta(days=100)
# print(future_date)

# 26. Find the date before 50 days from today.
# from datetime import date, timedelta

# today = date.today()
# Past_date = today - timedelta(days=50)
# print(Past_date)

# 27. Calculate how many days are left until New Year.
# from datetime import date

# today = date.today()
# new_year = date(today.year + 1, 1, 1)
# remaning_days = (new_year - today).days
# print("Days left until New Year :",remaning_days)

# 28. Check whether the year 2024 is a leap year.
# import calendar

# year = 2025

# if calendar.isleap(year):
#     print("leap Year")
# else:
#     print("Not a leap year")

# 29. Check whether the current year is a leap year.
# import calendar
# from datetime import date

# current_year = date.today().year

# if calendar.isleap(current_year):
#     print("Current year is a leap year")
# else:
#     print("Current year is not a leap year")
    
# 30. Find the total seconds between two datetime objects.
# from datetime import datetime

# dt1 = datetime(2025, 1, 1, 10, 0, 0)
# dt2 = datetime(2025, 1, 1, 12, 30, 0)

# difference = dt2 - dt1

# total_seconds = difference.total_seconds()
# print("Total seconds :", total_seconds)

# 31. Create two datetime objects and compare which one is greater.
# 32. Check whether a given date is in the future or past.
# 33. Print the current month name.
# 34. Print the current month's full name and abbreviated name.
# 35. Print the current day name and abbreviated day name.
# 36. Find the first day of the current month.
# 37. Find the last day of the current month.
# 38. Create a datetime object from user input:
#     YYYY-MM-DD
# 39. Take a date from the user and display the weekday name.
# 40. Take a date from the user and calculate how many days have passed since that date.
# 41. Take a date from the user and calculate how many days remain until that date.
# 42. Print today's date in ISO format.
# 43. Convert an ISO format string into a datetime object.
# 44. Create a datetime object and replace its year with 2030.
# 45. Replace the month and day of a datetime object.
# 46. Find the current timestamp.
# 47. Convert a timestamp into a datetime object.
# 48. Find the number of minutes between two datetime values.
# 49. Find the number of hours between two datetime values.
# 50. Display the current datetime in the format:
#     Monday, 08 June 2026 10:30:45 AM
# 51. Generate all dates between:
#     01-01-2025 and 10-01-2025
# 52. Print the next 30 dates from today.
# 53. Print the previous 15 dates from today.
# 54. Count how many Sundays occur in a given month.
# 55. Find the next Monday from today's date.
# 56. Find the previous Friday from today's date.
# 57. Calculate the number of weekends between two dates.
# 58. Check if a given date falls on a weekend.
# 59. Find the difference between two user-entered dates.
# 60. Create a digital clock that updates every second using datetime.