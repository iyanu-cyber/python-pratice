# print("Hello World")
# print("*" * 10)

# variables
# students_count = 1000
# print(students_count)
# rating = 4.99  # flaoting point number
# is_published = True/False   # boolean
# course_name = "Python Programming"  # strings

# strings
# course = "Python Programming"
# print(len(course))
# print(course[0])
# print(course[-1])
# print(course[0:3])
# print(course[0:])
# print(course[:3])
# print(course[:])

# espace sequences
# \"
# \'
# \\
# \n
# course = "Python \nProgramming"
# print(course)

# formatted strings
# first = "Toheeb"
# last = "Adeniyi"
# full = f"{first} {last}"
# print(full)

# string methods
# course = "  python programming"
# print(course.upper())
# print(course.lower())
# print(course.title())
# print(course.strip())
# print(course.lstrip())
# print(course.rstrip())
# print(course.find("pro"))
# print(course.replace("p", "j"))
# print("pro" in course)
# print("swift" not in course)

# numbers
# print(10 + 3)
# print(10 / 3)
# print(10 // 3)
# print(10 % 3)
# print(10 * 3)
# print(10 ** 3)


# x = 10
# x = x + 3
# x += 3

# working with numbers
# import math

# print(round(2.9))
# print(abs(-2.9))
# print(math.ceil(2.2))

# Type Conversion
# int(x
# float(x)
# bool(x)
# str(x)
# x = input("x: ")
# y = int(x) + 1
# print(f"x: {x}, y: {y}")

# Conditional Statements

# temperature = 15
# if temperature > 30:
#     print("It's warm")
#     print("Drink water")
# elif temperature > 20:
#     print("It's nice")
# else:
#     print("It's cold")
# print("Done")

# Ternary Operator
# age = 22
# if age >= 18:
#     print("Eligible")
# else:
#     print("Not Eligible")
# # OR
# age = 12
# message = "Eligible" if age >= 18 else "Not Eligible"
# print(message)

# Logical Operators
# and, or, not
# AND: both
# OR: at least one

# high_income = False
# good_credit = True

# if high_income and good_credit:
#     print("Eligible")
# else:
#     print("Not Eligible")

# high_income = False
# good_credit = True
# student = False

# if not student:
#     print("Eligible")
# else:
#     print("Not Eligible")

# high_income = False
# good_credit = True
# student = False

# if (high_income or good_credit) and not student:
#     print("Eligible")
# else:
#     print("Not Eligible")

# Short-circuit Evalution

# high_income = False
# good_credit = True
# student = True

# if high_income or good_credit or not student:
#     print("Eligible")

# Chaining Comparison Operators

# age should be between 18 and 65
# age = 22
# if 18 <= age < 65:
#     print("Eligible")

# Quiz

# if 10 == "10":
#     print("a")
# elif "bag" > "apple" and "bag " > "cat":
#     print("b")
# else:
#     print("c")

# For Loops

# for number in range(3):
#     print("Attempt")


# for number in range(3):
#     print("Attempt", number + 1)

# for number in range(3):
#     print("Attempt", number, (number + 1) * ".")

# for number in range(3):
#     print("Attempt", number + 1, (number + 1) * ".")

# for number in range(1, 4):
#     print("Attempt", number, number * ".")

# for number in range(1, 10, 2):
#     print("Attempt", number, number * ".")

# for number in range(1, 11, 3):
#     print("Attempt", number, number * ".")

# For..Else

# successful = True
# for number in range(3):
#     print("Attempt")
#     if successful:
#         print("Sucessful")
#         break

# successful = False
# for number in range(3):
#     print("Attempt")
#     if successful:
#         print("Sucessful")
#         break
# else:
#     print("Attempted 3 times and failed")

# successful = True
# for number in range(3):
#     print("Attempt")
#     if successful:
#         print("Sucessful")
#         break
# else:
#     print("Attempted 3 times and failed")

# Nested Loops

# for x in range(5):
#     for y in range(3):
#         print(f"({x}, {y})")

# Iterables
# print(type(5))
# print(type(range(5)))

# for x in "Python":
#     print(x)

# for x in [1, 2, 3, 4]:
#     print(x)

# while loops
# number = 100
# while number > 0:
#     print(number)
#     number //= 2


# command = ""
# while command.lower() != "quit":
#     command = input(">")
#     print("ECHO", command)

# Infinite loops
# while True:
#     command = input(">")
#     print("ECHO", command)
#     if command.lower() == "quit":
#         break

# exercise

# count = 0
# for number in range(1, 10):
#     if number % 2 == 0:
#         count += 1
#         print(number)
# print(f"we have {count} even numbers")

# Functions

# def greet():
#     print("Hi there")
#     print("Welcome aboard")


# greet()

# Arguments
# def greet(first_name, last_name):
#     print(f"hi {first_name} {last_name}")
#     print("Welcome aboard")


# greet("Toheeeb", "Adeniyi")
# greet("Toheeb", "Iyanuoluwa")

# Types of Functions
# def greet(name):
#     print(F"Hi {name}")


# greet("Toheeb")

# Keyword Arguments
# def increment(number, by):
#     return number + by


# result = increment(2, 1)
# print(result)
# # OR


# def increment(number, by):
#     return number + by


# print(increment(2, 1))

# Default Arguments
# def increment(number, by=1):
#     return number + by


# print(increment(2))


# def increment(number, by=1):
#     return number + by


# print(increment(2, 5))

# *args, wait, what?
# def multiply(*numbers):
#     print(numbers)


# multiply(2, 3, 4, 5)

# # in loops


# def multiply(*numbers):
#     for number in numbers:
#         print(number)


# multiply(2, 3, 4, 5)

# # calucating the producr if the number


# def multiply(*numbers):
#     total = 1
#     for number in numbers:
#         total *= number
#     return total


# print(multiply(2, 3, 4, 5))

# Problem: Dice Rolling Game

# name = input("What is your name? ")
# print("Hi " + name)

# name = input("what is your name? ")
# favorite_color = input("What is your favorite color? ")
# print(name + " likes " + favorite_color)


# birth_year = input("Birth year: ")
# print(type(birth_year))
# age = 2025 - int(birth_year)
# print(type(age))
# print(age)

# Exercise
# weight_lbs = input("Weight (lbs): ")
# weight_kg = int(weight_lbs) * 0.45
# print(weight_kg)

# is_hot = False
# is_cold = False

# if is_hot:
#     print("it's a hot day")
#     print("Drink plenty of water")
# elif is_cold:
#     print("it's a cold day")
#     print("wear warm clothes")
# else:
#     print("it's a lovely day")


# print("Enjoy your day")

# price = 1000000
# has_good_credit = True

# if has_good_credit:
#     down_payment = 0.1 * price
# else:
#     down_payment = 0.2 * price
# print(f"Down payment: ${down_payment}")

# temperature = 35

# if temperature > 30:
#     print("it's a hot day")
# else:
#     print("it's not a hot day")

# weight = int(input("Weight: "))
# unit = input("(L)bs or (k)g: ")
# if unit.upper() == "L":
#     converted = weight * 0.45
#     print(f"You are {converted} kilos")
# else:
#     converted = weight / 0.45
#     print(f"You are {converted} pounds")

# i = 1
# while i <= 5:
#     print("*" * i)
#     i = i + 1
# print("Done")

# secret_number = 9
# guess_count = 0
# guess_limit = 3
# while guess_count < guess_limit:
#     guess = int(input("Guess: "))
#     guess_count += 1
#     if guess == secret_number:
#         print("You won!")
#         break
# else:
#     print("Sorry, you failed")

# for x in range(4):
#     for y in range(3):
#         print(f'({x}, {y})')

# numbers = [5, 2, 5, 2, 2]
# for x_count in numbers:
#     output = ""
#     for count in range(x_count):
#         output += "x"
#     print(output)

# names = ["John", "Bob", "Mosh", "sarah", "Mary"]
# names[0] = "Jon"
# print(names)

# numbers = [3, 6, 2, 8, 4, 10]
# max = numbers[0]
# for number in numbers:
#     if number > max:
#         max = number
# print(max)


# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# for row in matrix:
#     for item in row:
#         print(item)

# numbers = [2, 2, 4, 6, 3, 4, 6, 1]
# uniques = []
# for number in numbers:
#     if number not in uniques:
#         uniques.append(number)
# print(uniques)

# tuples
# numbers = (1, 2, 3)
# print(numbers[0])

# unpacking

# coordinates = (1, 2, 3)
# x, y, z = coordinates
# print(y)

# dictionary
# customer = {
#     "name": "John Smith",
#     "age": 30,
#     "is_verified": True
# }
# print(customer["name"])

# customer = {
#     "name": "John Smith",
#     "age": 30,
#     "is_verified": True
# }
# customer["name"] = "Jack Smith"
# print(customer["name"])

# phone = input("Phone: ")
# digit_mapping = {"1": "one", "2": "two", "3": "three", "4": "four"}
# output = ""
# for ch in phone:
#     output += digit_mapping.get(ch, "!") + " "
# print(output)

# Emoji converter

# message = input(">")
# words = message.split(" ")
# emojis = {":)": "😀", ":(": "😔"}
# output = ""
# for word in words:
#     output += emojis.get(word, word) + " "
# print(output)

# Functions
# def greet_user(first_name, last_name):
#     print(f"Hi {first_name} {last_name}!")
#     print("Welcome aborad")


# print("start")
# greet_user("Mary", "Smith")
# print("finish")

# keyword argument
# def greet_user(first_name, last_name):
#     print(f"Hi {first_name} {last_name}!")
#     print("Welcome aborad")


# print("start")
# greet_user(last_name="Smith", first_name="Mary")
# print("finish")

# Return Statement
# def square(number):
#     return number * number

# print(square(3))

# Creating a reuseable function

# def emoji_converter(message):
#     words = message.split(" ")

#     emojis = {":)": "😀", ":(": "😔"}
#     output = ""
#     for word in words:
#         output += emojis.get(word, word) + " "
#     return output


# message = input(">")

# print(emoji_converter(message))

# Exceptions
# try:
#     age = int(input("Age: "))
#     income = 2000
#     risk = income / age
#     print(age)
# except ZeroDivisionError:
#     print("Age cannot be 0.")
# except ValueError:
#      print("Invalid value")

# Classes
# class Point:
#     def move(self):
#         print("move")

#     def draw(self):
#         print("draw")


# point1 = Point()
# point1.x = 10
# point1.y = 20
# print(point1.x)
# point1.draw()

# point2 = Point()
# point2.x = 1
# print(point2.x)

# Constructors
# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def move(self):
#         print("move")

#     def draw(self):
#         print("draw")


# point = Point(10, 20)
# point.x = 11
# print(point.x)

# Exercise

# class Person:
#     def __init__(self, name):
#         self.name = name

#     def talk(self):
#         print(f"Hi, I am {self.name}")


# john = Person("John Smith")
# john.talk()

# bob = Person("Bob Smith")
# bob.talk()

# inheritance

# class Mammal:
#     def walk(self):
#         print("walk")


# class Dog(Mammal):
#     def bark(self):
#         print("bark")


# class Cat(Mammal):
#     def be_annoying(self):
#         print("annoying")

# Modules

# cat1 = Cat()
# cat1.walk()
# cat1.be_annoying()

# from converters import kg_to_lbs
# import converters

# kg_to_lbs(100)

# print(converters.kg_to_lbs(70))

# exercise

# from utils import find_max

# from utils import find_max


# numbers = [10, 3, 6, 2]
# maximum = find_max(numbers)
# print(maximum)

# Packages

# import ecommerce.shipping
# ecommerce.shipping.calc_shipping()

# from ecommerce import shipping

# shipping.calc_shipping()

# Generating random values

# import random

# members = ["John", "Mary", "Bob", "Mosh"]
# leader = random.choice(members)
# print(leader)

# excerise

# import random


# class Dice:
#     def roll(self):
#         first = random.randint(1, 6)
#         second = random.randint(1, 6)
#         return first, second


# dice = Dice()
# print(dice.roll())

# Files and Directories

# from pathlib import Path

# path = Path()
# for file in path.glob("* "):
#     print(file)

# Excel spreadsheets
# import openpyxl as xl
# from openpyxl.chart import BarChart, Reference

# wb = xl. load_workbook("transactions.xlsx")
# sheet = wb["Sheet1"]
# cell = sheet["a1"]
# cell = sheet.cell(1, 1)

# for row in range(2, sheet.max_row + 1):
#     cell = sheet.cell(row, 3)
#     corrected_price = cell.value * 0.9
#     corrected_price_cell = sheet.cell(row, 4)
#     corrected_price_cell.value = corrected_price

# values = Reference(sheet, min_row=2, max_row=sheet.max_row,
#                    min_col=4, max_col=4)

# chart = BarChart()
# chart.add_data(values)
# sheet.add_chart(chart, "e2")

# wb.save("transactions4.xlsx")


# import openpyxl as xl
# from openpyxl.chart import BarChart, Reference


# def process_workbook(filename):
#     wb = xl. load_workbook(filename)
#     sheet = wb["Sheet1"]
#     for row in range(2, sheet.max_row + 1):
#         cell = sheet.cell(row, 3)
#         corrected_price = cell.value * 0.9
#         corrected_price_cell = sheet.cell(row, 4)
#         corrected_price_cell.value = corrected_price
#     values = Reference(sheet, min_row=2, max_row=sheet.max_row,
#                        min_col=4, max_col=4)
#     chart = BarChart()
#     chart.add_data(values)
#     sheet.add_chart(chart, "e2")
#     wb.save(filename)

# ANSI escape codes

# RED = "\033[91m"
# BLUE = "\033[94m"
# GREEN   = "\033[32m"
# YELLOW  = "\033[33m"
# BLUE    = "\033[34m"
# MAGENTA = "\033[35m"
# CYAN    = "\033[36m"
# WHITE   = "\033[37m"
# RESET = "\033[0m"

# List Overlap

# first_list = [1, 2, 3, 4]
# second_list = [3, 4, 5, 6]


# def get_common_numbers(list1, list2):

#     common_number = list(set(list1) & set(list2))
#     return common_number


# common_numbers = get_common_numbers(first_list, second_list)

# print(common_numbers)

# List Remove Duplicate

# list = [1, 2, 2, 3, 4, 4, 5]
# unique = []
# for number in list:
#     if number not in unique:
#         unique.append(number)
# print(unique)

# Palindrome Checker

# def is_palindrome(test):
#     cleaned = ''.join(char.lower() for char in test if char.isalnum())
#     return cleaned == cleaned[::-1]


# print(is_palindrome("radar"))
