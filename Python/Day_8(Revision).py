# Challenge 1 — Basic Input

# Ask the user for:

# name
# age
# CGPA

# Then print:

# Name: Janet
# Age: 22
# CGPA: 8.5

name = input("Enter your name : ")
age = int(input("Enter your age : "))
cgpa = float(input("Enter your CGPA : "))
print(f"Name: {name}")
print(f"Age: {age}")
print(f"CGPA: {cgpa}")

# Challenge 2 — Condition

# Ask for a number.

# Print:

# Positive
# Negative
# Zero

# depending on its value.

number = int(input("Enter a number : "))
if number == 0:
    print("Zero")
elif number > 0:
    print("Positive")
else:
    print("Negative")

# Challenge 3 — Loop

# Print all numbers from 1 to 20.

# Then print only the even numbers from 1 to 20.

for i in range(1,21):
    print(i,end=" ")

for j in range(1,21):
    if j % 2 == 0:
        print(j,end=" ")

# Challenge 4 — Problem Solving

# Ask the user for a number and calculate its factorial.

# For example:

# 5 → 120

fact = int(input("Enter a number for factorial : "))
result = 1
for i in range(1,fact+1):
    result *= i
print(result)

# Challenge 5 — String

# Ask the user for a string.

# Return/print:

# length
# first character
# last character
# reversed string 

string = input("Enter a string : ")
rev = " "
for ch in string:
    rev = ch + rev
print(len(string))
print(string[0])
print(string[-1])
print(rev)

# Challenge 6 — Function

# Create:

# is_prime(number)

# It should return:

# True

# if the number is prime and:

# False

# otherwise.

def is_prime(number):
    if number <= 1:
        return False

    for i in range(2,number):
        if number % i == 0:
            return False

    return True

result = is_prime(7)
print(result)

# Challenge 7 — List

# Given:

# numbers = [12, 5, 8, 21, 3, 16]

# Using a loop:

# Find the largest number.
# Find the smallest number.
# Calculate the sum.
# Count how many even numbers exist.

numbers = [12, 5, 8, 21, 3, 16]
maximum = numbers[0]
minimum = numbers[0]
total = 0
count = 0
for i in range(len(numbers)):
    if numbers[i] > maximum:
        maximum = numbers[i]
        
    if numbers[i] < minimum:
        minimum = numbers[i]

print(maximum)
print(minimum)

for num in numbers:
    total += num
print(total)

for num in numbers:
    if num % 2 == 0:
        count += 1
print(count)

# Challenge 8 — Dictionary

# Given:

# numbers = [2, 3, 2, 5, 3, 2, 7, 5]

# Build a frequency dictionary.

# Expected:

# 2 → 3
# 3 → 2
# 5 → 2
# 7 → 1

numbers = [2, 3, 2, 5, 3, 2, 7, 5]
frequency = {}
for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

print(frequency)

# Challenge 9 — OOP

# Create:

# class Employee:

# It should have:

# name
# salary

# Use __init__().

# Create:

# display_info()

# Then create:

# employee1 = Employee("Janet", 50000)

# and display the information.

class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")

employee1 = Employee("Janet", 50000)
employee1.display_info()

# Challenge 10 — Combine Everything

# Build a small Student Management Program.

# It should:

# Ask for the student's name.
# Ask for three marks.
# Store the marks in a list.
# Calculate the total.
# Calculate the average.
# Determine the grade using conditions.
# Use functions for the calculations.
# Store student information in a dictionary or create a Student class.
# Display the final information.

def calculations(marks):
    total = 0
    for mark in marks:
        total += mark
    avrg = total / len(marks)
    if avrg >= 90 and avrg <=100:
        grade = "A"
    elif avrg >= 80:
        grade= "B"
    elif avrg >= 70:
        grade = "C"
    elif avrg >= 60:
        grade = "D"
    else:
        grade = "E"
    return total, avrg, grade

print("                 Student Management Program           ")
name = input("Enter your name : ")
mark_1 = int(input("Enter Mark 1 : "))
mark_2 = int(input("Enter Mark 2 : "))
mark_3 = int(input("Enter Mark 3 : "))
marks = [mark_1, mark_2, mark_3]

total_marks, avrg_marks, grade = calculations(marks)

student_data = {
    "name": name,
    "marks": marks,
    "total": total_marks,
    "average": avrg_marks,
    "grade": grade
}

# 5. Display the final information cleanly
print("\n==============================")
print("       STUDENT REPORT         ")
print("==============================")
print(f"Name:    {student_data['name']}")
print(f"Marks:   {student_data['marks']}")
print(f"Total:   {student_data['total']}/300")
print(f"Average: {student_data['average']:.2f}")
print(f"Grade:   {student_data['grade']}")
print("==============================")