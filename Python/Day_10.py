# 🎯 Exercise: Student Performance Manager

# Build a small Student Performance Manager using Python.

# Your program should allow the user to:

# ===== Student Performance Manager =====


# 1. Add Student
# 2. View Students
# 3. Search Student
# 4. Show Top Student
# 5. Exit
# What your program should store

# For every student:

# Name
# Age
# Marks

# You can store students using either:

# Option A — list of dictionaries

# or, if you want a slightly bigger challenge:

# Option B — a Student class

# Since you've already learned OOP, I'd actually prefer Option B, but Option A is completely acceptable.

# Feature 1 — Add Student

# Ask:

# Enter student name:
# Enter student age:
# Enter student marks:

# Store the student.

# You should handle invalid input using exception handling.

# For example:

# Enter age: abc


# Invalid age. Please enter a number.
# Feature 2 — View Students

# Display all students.

# Example:

# ----- Students -----


# Name: Janet
# Age: 22
# Marks: 87


# Name: Rahul
# Age: 21
# Marks: 92

# Use a loop.

# Feature 3 — Search Student

# Ask:

# Enter student name:

# Search through your stored students.

# If found:

# Student Found
# Name: Janet
# Age: 22
# Marks: 87

# If not:

# Student not found.

# Feature 4 — Show Top Student

# Find the student with the highest marks.

# Example:

# Top Student
# Name: Rahul
# Marks: 92

# Don't use max() immediately.

# Feature 5 — Save Students to a File

# When the user exits, save the students into:

# students.txt

# For example:

# Janet,22,87
# Rahul,21,92

# This tests your file handling.

# Feature 6 — Load Existing Students

# When the program starts, check whether:

# students.txt

# exists.

# If it does:

# → read the file
# → recreate the student data
# → allow the user to continue using the program.

# If it doesn't:

# → start with an empty student list.

# And if something goes wrong while reading the file, handle it gracefully.

import os

class Student:
    def __init__(self,name,age,marks):
        self.name = name
        self.age = age
        self.marks = marks

students = []
exist = os.path.exists("students.txt")
if exist:
    with open("students.txt","r") as file:
        for line in file:
          new = line.strip().split(",")
          name = new[0].strip()
          age = int(new[1].strip())
          marks = int(new[2].strip())
          student = Student(name,age,marks)
          students.append(student)

while True:
    print("===== Student Performance Manager =====")
    print("1.Add Student")
    print("2.View Students")
    print("3.Search Student")
    print("4.Show Top Student")
    print("5.Exit")
    
    try:
        user= int(input("Enter your choice : "))
        if user == 1:
            try:
                name = input("Enter your name : ")
                age = int(input("Enter your age : "))
                marks = int(input("Enter your marks : "))
                student = Student(name,age,marks)
                students.append(student)
            except ValueError:
                print("Invalid input. Please enter a valid input.")

        elif user == 2:
            if not students :
                print("No students available")

            else:
                for student in students:
                    print(f"Name : {student.name}")
                    print(f"Age : {student.age}")
                    print(f"Marks : {student.marks}")
    
                
        elif user == 3:
            search = input("Enter name of the student : ")
            found = False
            for student in students:
                if student.name == search:
                    found = True
                    print("Student Found")
                    print(f"Name : {student.name}")
                    print(f"Age : {student.age}")
                    print(f"Marks : {student.marks}")
                    break
            if not found:
                print("Student Not Found")

        elif user == 4:
            if not students:
                print("No Students Available")
            else:
                top_student = students[0]
                maximum_score = students[0].marks
                for student in students:
                    if student.marks > maximum_score:
                        maximum_score = student.marks
                        top_student = student
                print("Top Student")
                print(f"Name : {top_student.name}")
                print(f"Marks : {top_student.marks}")

        elif user == 5: 
            with open("students.txt","w") as file:
                for student in students:
                    file.write(f"{student.name}, {student.age}, {student.marks}\n")
            print("Saved successfully")
            print("Goodbye!")
            break
        else:
            print("Please enter a choice between 1 and 5.")

    except ValueError:
        print("Invalid choice. Please enter a number between 1 and 5.")