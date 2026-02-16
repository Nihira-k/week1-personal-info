# Personal Information Manager
# Week 1 Python Basics Project
# Created by: Nihira K

# Welcome Message
print("=" * 40)
print("    PERSONAL INFORMATION MANAGER")
print("=" * 40)
print()


# Static Information (Variables)

name = "Nihira K"      # String
age = 20               # Integer
city = "Chennai"       # String
hobby = "Coding"       # String


# User Input

print("Please enter your details:")
print("-" * 30)

favorite_food = input("What is your favorite food? ")
while favorite_food == "":
    print("Input cannot be empty. Please try again.")
    favorite_food = input("What is your favorite food? ")

favorite_color = input("What is your favorite color? ")
while favorite_color == "":
    print("Input cannot be empty. Please try again.")
    favorite_color = input("What is your favorite color? ")


# Calculation

age_in_months = age * 12


# Display Output

print()
print("=" * 40)
print("        PERSONAL INFORMATION")
print("=" * 40)

print(f"Name: {name}")
print(f"Age: {age} years ({age_in_months} months old)")
print(f"City: {city}")
print(f"Hobby: {hobby}")
print()
print(f"Favorite Food: {favorite_food}")
print(f"Favorite Color: {favorite_color}")

# Goodbye Message
print("=" * 40)
print("Thank you for using the program!")
print("=" * 40)
