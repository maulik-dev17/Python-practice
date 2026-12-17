# Beginner level — Exercises 1–5
# Beginner
# Exercise 1: Basic Exception Handling
# - Ask the user to enter two numbers.
# - Divide the first number by the second.
# - Handle the error if the user enters zero as the divisor.
# - Display an appropriate error message.
# Exercise 2: ValueError Handling
# - Ask the user to enter their age.
# - Convert the input into an integer.
# - Handle ValueError if the user enters text instead of a number.
# - Display a suitable message.
# Exercise 3: Multiple Exceptions
# - Create a list containing five numbers.
# - Ask the user to enter an index.
# - Display the element at that index.
# - Handle IndexError and ValueError separately.
# Exercise 4: FileNotFoundError
# - Ask the user to enter a filename.
# - Try to open that file in read mode.
# - Display its content.
# - Handle FileNotFoundError if the file does not exist.
# Exercise 5: TypeError Handling
# - Create two variables containing different data types.
# - Try to perform an operation that causes a TypeError.
# - Handle the exception.
# - Display an understandable error message.
# Intermediate level — Exercises 6–10
# Intermediate
# Exercise 6: Try-Except-Else
# - Ask the user for two numbers.
# - Divide the first number by the second.
# - Use try, except, and else.
# - Display the result only when no exception occurs.
# Exercise 7: Finally Block
# - Create a program that opens a file.
# - Read its contents.
# - Use finally to display a message indicating that the operation has finished.
# - Make sure the file is closed properly.
# Exercise 8: Multiple Except Blocks
# - Ask the user to enter a number.
# - Perform division and list indexing operations.
# - Handle ValueError, ZeroDivisionError, and IndexError using separate exception blocks.
# Exercise 9: Exception Handling in Functions
# - Create a function called calculate_average().
# - Accept a list of numbers.
# - Calculate and return the average.
# - Handle an empty list and invalid input appropriately.
# Exercise 10: Raise an Exception
# - Create a function that accepts a user's age.
# - If the age is negative, raise a ValueError.
# - If the age is below 18, display an appropriate message.
# - Otherwise, allow registration.
# Advanced level — Exercises 11–15
# Advanced
# Exercise 11: Custom Exception
# - Create a custom exception called InsufficientBalanceError.
# - Create a bank account class.
# - Implement a withdrawal method.
# - Raise your custom exception when the withdrawal amount exceeds the available balance.
# Exercise 12: Password Validation
# - Create a password validation function.
# - Require at least eight characters.
# - Require at least one uppercase letter.
# - Require at least one number.
# - Raise custom exceptions for invalid passwords.
# Exercise 13: Retry Mechanism
# - Create a program that asks the user to enter a valid integer.
# - Allow a maximum of three attempts.
# - Handle invalid inputs.
# - Display a failure message after three unsuccessful attempts.
# Exercise 14: Safe Calculator

# Create a calculator supporting:
# - Addition
# - Subtraction
# - Multiplication
# - Division
# - Modulus
# - Power
# Requirements:
# - Handle invalid input.
# - Handle division by zero.
# - Handle unsupported operations.
# - Use functions for each operation.
# - Use exception handling appropriately.
# Exercise 15: Bank Management System

# Build a small bank management program.

# Requirements:
# - Create an account.
# - Deposit money.
# - Withdraw money.
# - Check account balance.
# - Handle insufficient balance.
# - Handle invalid amounts.
# - Create at least two custom exceptions.
# - Keep the program running even when an operation fails.