# -------------------------
# Addition
# -------------------------
a = 5
b = 3
print(a + b)


# -------------------------
# Lists
# -------------------------
a = ["Rachit", "Vaishnavi", "Shalini"]
print(a)


# -------------------------
# Tuples
# -------------------------
a = (1, "Rachit", True)
print(a[1])

a = ("Rachit", "abc", "qwe")
print(a[:3])


# -------------------------
# Sets (unordered, unindexed)
# -------------------------
a = {1, 2, 3, 4, 5, "Rachit", "Vaishnavi"}
print(a)


# -------------------------
# Dictionary
# -------------------------
a = {"Name": "Rachit", "Age": 21, "College": "ABC"}
print(a["College"])


# -------------------------
# While Loop
# -------------------------
count = 5
while count > 0:
    if count % 2 == 0:
        print(f"{count} is even")
    else:
        print(f"{count} is odd")
    count -= 1


# -------------------------
# For Loop
# -------------------------
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9]

for num in nums:
    if num % 2 == 0:
        print(f"{num} is even")
    else:
        print(f"{num} is odd")


for i in range(1, 11):
    print(i)


# -------------------------
# Grade Checking
# -------------------------
grades = (62, 75, 83, 23, 45, 55, 35, 88, 92, 100)

for grade in grades:
    if grade >= 85:
        print("Grade A")
    elif grade >= 65:
        print("Grade B")
    elif grade >= 35:
        print("Grade C")
    else:
        print("Fail")


# -------------------------
# Student Grades
# -------------------------
student_marks = {
    "Rachit": 62,
    "Vaishnavi": 75,
    "Shalini": 83,
    "Amit": 23,
    "Neha": 45,
    "Rahul": 55,
    "Priya": 35,
    "Ankit": 88
}

for student, marks in student_marks.items():
    if marks >= 90:
        grade = 'A+'
    elif marks >= 80:
        grade = 'A'
    elif marks >= 70:
        grade = 'B'
    elif marks >= 60:
        grade = 'C'
    elif marks >= 50:
        grade = 'D'
    else:
        grade = 'F'

    print(f"{student} scored {marks} and grade {grade}.")


# -------------------------
# BOOK SYSTEM
# -------------------------
def book_system():
    books = {
        1: "Book 1: 'The Great Gatsby' by F. Scott Fitzgerald",
        2: "Book 2: 'To Kill a Mockingbird' by Harper Lee",
        3: "Book 3: '1984' by George Orwell",
        4: "Book 4: 'Pride and Prejudice' by Jane Austen",
        5: "Book 5: 'Moby-Dick' by Herman Melville"
    }

    print("Available Books:")
    for key, value in books.items():
        print(value)

    try:
        number = int(input("\nEnter the book number: "))
        if number in books:
            print(f"You selected: {books[number]}")
        else:
            print("Book not found.")
    except ValueError:
        print("Invalid input. Please enter a number.")


# book_system()  # Uncomment to run


# -------------------------
# Random Number Checks
# -------------------------
import random
import math

print("Power of (2,3):", pow(2, 3))
print("Square root of 25:", math.sqrt(25))
print("Value of pi:", math.pi)
print("Ceil of 4.3:", math.ceil(4.3))
print("Floor of 4.8:", math.floor(4.8))


def random_value_check():
    num = random.randint(-100, 100)
    print(f"\nRandom number generated: {num}")

    # Positive / Negative
    if num > 0:
        print("Positive")
    elif num < 0:
        print("Negative")
    else:
        print("Zero")

    # Divisible by 5
    if num % 5 == 0:
        print("Divisible by 5")
    else:
        print("Not divisible by 5")

    # Even or Odd
    if num % 2 == 0:
        print("Even")
    else:
        print("Odd")


random_value_check()


# -------------------------
# Classes - Calculator
# -------------------------
class Calculator:
    def add(self, a, b):
        return a + b


calc = Calculator()
print(calc.add(5, 3))


# -------------------------
# Classes - Person
# -------------------------
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


p1 = Person("Rachit", 23)
print(p1.name)
print(p1.age)


# -------------------------
# Rectangle Class
# -------------------------
class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth


# L = float(input("Enter length: "))
# B = float(input("Enter breadth: "))
# rect = Rectangle(L, B)
# print("Area =", rect.area())


# -------------------------
# Car Class
# -------------------------
class Car:
    def __init__(self, brand, colour):
        self.brand = brand
        self.colour = colour

    def drive(self):
        print(f"{self.colour} {self.brand} is driving")


car1 = Car("BMW", "Black")
car2 = Car("Tesla", "White")

car1.drive()
car2.drive()


# -------------------------
# BankAccount (Encapsulation)
# -------------------------
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance  # private

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance


account = BankAccount(1000)
account.deposit(500)
print(account.get_balance())


# -------------------------
# Inheritance
# -------------------------
class Animal:
    def speak(self):
        print("Animal speaks")


class Dog(Animal):
    def speak(self):
        print("Dog barks")


dog = Dog()
dog.speak()


# -------------------------
# Polymorphism
# -------------------------
class Cat:
    def sound(self):
        return "Meow"


class Dog2:
    def sound(self):
        return "Woof"


for animal in (Cat(), Dog2()):
    print(animal.sound())


# -------------------------
# Pandas
# -------------------------
import pandas as pd

data = [10, 20, 30, 40]
s = pd.Series(data)
print(s)

data = {
    'Name': ['Ritik', 'Aman', 'Priye', 'Neha'],
    'Age': [21, 23, 22, 20],
    'Marks': [85, 90, 78, 88]
}
df = pd.DataFrame(data)
print(df)
print("Pandas version:", pd.__version__)

# -------------------------
# BOOK SYSTEM (Corrected)
# -------------------------

def book_system():
    books = {
        1: "Book 1: 'The Great Gatsby' by F. Scott Fitzgerald",
        2: "Book 2: 'To Kill a Mockingbird' by Harper Lee",
        3: "Book 3: '1984' by George Orwell",
        4: "Book 4: 'Pride and Prejudice' by Jane Austen",
        5: "Book 5: 'Moby-Dick' by Herman Melville"
    }

    print("Available Books:")
    for number, name in books.items():
        print(f"{number}. {name}")

    number = int(input("\nEnter the book number: "))

    if number in books:
        print(f"\nYou selected: {books[number]}")
    else:
        print("\nBook not found")


# Call the function
book_system()



# -------------------------
# Math Functions
# -------------------------
print("Power of 2,3:", pow(2, 3))

import math
print("Ceil of 4.3:", math.ceil(4.3))



# -------------------------
# Random Number Check
# -------------------------

import random

def random_value_check():
    num = random.randint(-100, 100)
    print(f"\nRandom number generated: {num}")

    if num > 0:
        print("The number is positive.")
    elif num < 0:
        print("The number is negative.")
    else:
        print("The number is zero.")

    if num % 5 == 0:
        print("The number is divisible by 5.")
    else:
        print("The number is not divisible by 5.")

    if num % 2 == 0:
        print("The number is even.")
    else:
        print("The number is odd.")


# Run the function
random_value_check()



# -------------------------
# Class Example
# -------------------------

class abc:
    def __init__(self, age, name):
        self.name = name
        self.age = age

p1 = abc(23, "Rachit")
print(p1.name)
print(p1.age)



# -------------------------
# Rectangle Class
# -------------------------

class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth
