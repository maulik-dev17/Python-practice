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
# from datetime import datetime

# dt1 = datetime(2025, 1, 10)
# dt2 = datetime(2025, 5, 20)

# if dt1 > dt2:
#     print("First datetime is greater")
# else:
#     print("Second datetime id greater")

# 32. Check whether a given date is in the future or past.
# from datetime import date

# given_date = date(2026, 12, 17)
# today = date.today()

# if given_date > today:
#     print("Future date")
# elif given_date < today:
#     print("Past date")
# else:
#     print("Today")

# 33. Print the current month name.
# from datetime import datetime

# now = datetime.now()

# print(now.strftime("%B"))

# 34. Print the current month's full name and abbreviated name.
# from datetime import datetime

# now = datetime.now()

# print("Full Month:", now.strftime("%B"))
# print("Short Month:", now.strftime("%b"))

# 35. Print the current day name and abbreviated day name.
# from datetime import datetime

# now = datetime.now()

# print("Full Day:", now.strftime("%A"))
# print("Short Day:", now.strftime("%a"))

# 36. Find the first day of the current month.
# from datetime import date

# today = date.today()

# frist_day = today.replace(day=1)

# print(frist_day)

# 37. Find the last day of the current month.
# import calendar
# from datetime import date

# today = date.today()

# last_day_number = calendar.monthrange(
#     today.year, today.month
# )[1]

# last_day = today.replace(day=last_day_number)

# print(last_day)

# 38. Create a datetime object from user input:
#     YYYY-MM-DD
# from datetime import datetime

# user_date = input("Enter date (YYYY-MM-DD): ")

# converted_date = datetime.strptime(
#     user_date, "%Y-%m-%d"
# )

# print(converted_date)

# 39. Take a date from the user and display the weekday name.
# from datetime import datetime

# user_date = input("Enter date (YYYY-MM-DD): ")

# converted_date = datetime.strptime(
#     user_date, "%Y-%m-%d"
# )

# print("Weekday:", converted_date.strftime("%A"))

# 40. Take a date from the user and calculate how many days have passed since that date.
# from datetime import date, datetime

# user_date = input("Enter date (YYYY-MM-DD): ")

# converted_date = datetime.strptime(
#     user_date, "%Y-%m-%d"
# ).date()

# today = date.today()

# difference = today - converted_date

# print("Days passed:", difference.days)

# 41. Take a date from the user and calculate how many days remain until that date.
# from datetime import date, datetime

# user_date = input("Enter date (YYYY-MM-DD) :")
# converted_date = datetime.strftime(
#     user_date, "%Y-%M-%d"
# ).date()

# today = date.today()

# remaning_days = (converted_date - today).days

# if remaning_days > 0:
#     print("Days remaining:", remaning_days)
# elif remaning_days < 0:
#     print("This date has already passed")
# else:
#     print("This date is today")

# 42. Print today's date in ISO format.

# from datetime import date

# today = date.today()
# print(today.isoformat())

# 43. Convert an ISO format string into a datetime object.

# from datetime import datetime

# iso_string = "2025-12-28T10:30:15"
# converted_datetime = datetime.fromisoformat(iso_string)
# print(converted_datetime)

# 44. Create a datetime object and replace its year with 2030.
# from datetime import datetime 

# dt = datetime(2025, 8, 15, 10, 30, 45)
# new_datetime = dt.replace(year=2023)
# print(new_datetime)

# 45. Replace the month and day of a datetime object.
# from datetime import datetime

# dt = datetime(2025, 8, 15, 10, 30, 45)
# new_datetime = dt.replace(month=12, day=25)
# print(new_datetime)

# 46. Find the current timestamp.
# from datetime import datetime

# timestamp = datetime.now().timestamp()
# print(timestamp)

# 47. Convert a timestamp into a datetime object.
# from datetime import datetime

# timestamp = 1797488496.869287
# coverted_datetime = datetime.fromtimestamp(timestamp)
# print(coverted_datetime)

# 48. Find the number of minutes between two datetime values.
# from datetime import datetime

# dt1 = datetime(2025, 1, 1, 10, 0)
# dt2 = datetime(2025, 1, 1, 12, 30)

# difference = dt2 - dt1

# hours = difference.total_seconds() / 60
# print("Total hours :", hours)

# 49. Find the number of hours between two datetime values.
# from datetime import datetime

# dt1 = datetime(2025, 1, 1, 10, 0)
# dt2 = datetime(2025, 1, 1, 15, 30)

# difference = dt2 - dt1

# hours = difference.total_seconds() / 3600

# print("Total hours:", hours)

# 50. Display the current datetime in the format:
#     Monday, 08 June 2026 10:30:45 AM
# from datetime import datetime

# now = datetime.now()

# formatted_datetime = now.strftime(
#     "%A, %d %B %Y %I:%M:%S %p"
# )

# print(formatted_datetime)

# 51. Generate all dates between:
#     01-01-2025 and 10-01-2025
# from datetime import date, timedelta

# start_date = date(2025, 1, 1)
# end_date = date(2025, 1, 10)

# current_date = start_date

# while current_date <= end_date:
#     print(current_date)

#     current_date += timedelta(days=1)

# 52. Print the next 30 dates from today.
# from datetime import date, timedelta

# today = date.today()

# for i in range(1, 31):
#     next_date = today + timedelta(days=i)
#     print(next_date)

# 53. Print the previous 15 dates from today.
# from datetime import date, timedelta

# today = date.today()

# for i in range(1, 16):
#     previous_date = today - timedelta(days=i)
#     print(previous_date)

# 54. Count how many Sundays occur in a given month.
# import calendar

# year = 2025
# month = 8
# sunday_count = 0
# number_of_days = calendar.monthrange(year, month)[1]
# for day in range(1, number_of_days + 1):
#     weekday = calendar.weekday(year, month, day)
#     if weekday == 6:
#         sunday_count += 1

# print("Number of Sundays:", sunday_count)

# 55. Find the next Monday from today's date.
# from datetime import date, timedelta

# today = date.today()
# days_until_monday = (0 - today.weekday()) % 7
# if days_until_monday == 0:
#     days_until_monday = 7
# next_monday = today + timedelta(days=days_until_monday)
# print("Next Monday:", next_monday)

# 56. Find the previous Friday from today's date.
# from datetime import date, timedelta

# today = date.today()
# days_since_fridays = (today.weekday() - 4) % 7
# if days_since_fridays == 0:
#     days_since_fridays = 7
# previous_friday = today - timedelta(days=days_since_fridays)
# print("Previous Friday:", previous_friday)

# 57. Calculate the number of weekends between two dates.
# from datetime import date, timedelta

# start_date = date(2025, 1, 1)
# end_date = date(2025, 2, 1)

# weekend_count = 0

# current_date = start_date

# while current_date <= end_date:
#     if current_date.weekday() == 5:
#         weekend_count += 1
#     current_date += timedelta(days=1)

# print("Number of weekends :", weekend_count)

# 58. Check if a given date falls on a weekend.
# from datetime import date

# given_date = date(2025, 8, 16)

# if given_date.weekday() >= 5:
#     print("weekend")
# else:
#     print("weekdays")

# 59. Find the difference between two user-entered dates.
# from datetime import datetime

# date1 = input("Enter first date (YYYY-MM-DD): ")
# date2 = input("Enter second date (YYYY-MM-DD): ")

# dt1 = datetime.strptime(date1, "%Y-%m-%d")
# dt2 = datetime.strptime(date2, "%Y-%m-%d")

# difference = abs((dt2 - dt1).days)

# print("Difference:", difference, "days")

# 60. Create a digital clock that updates every second using datetime.
# from datetime import datetime
# import time

# while True:
#     current_time = datetime.now()
#     formatted_time = current_time.strftime(
#         "%H:%M:%S"
#     )
#     print("\rCurrent Time :", formatted_time, end="", flush=True)
#     time.sleep(1)