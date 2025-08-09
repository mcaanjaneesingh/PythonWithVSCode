# Decision making in Python
# This file demonstrates how to use if-else statements for decision making in Python.

age = int(input("Enter your age: "))  # Get user input for age and convert to integer

if age >= 18:
    print("You are eligible to vote.")  # If age is 18 or more
elif age < 18 and age > 15:
    print("You are eligible to apply for a driving license.")  # If age is between 16 and 17
else:
    print("You are not eligible for voting or driving license.")  # If age is less than 16
