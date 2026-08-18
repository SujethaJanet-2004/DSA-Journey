# Exercise 1 — Safe Division

# Ask the user for two numbers.

# Divide the first by the second.

# Handle:

# Invalid input
# Division by zero

try:
    num_1 = int(input("Enter number 1 : "))
    num_2 = int(input("Enter number 2 : "))
    result = num_1 / num_2
except ValueError:
    print("Invalid input")
except  ZeroDivisionError:
    print("You cannot divide by 0")
else:
    print(f"The result of division of 2 numbers : {result}")
finally:
    print("suceeded")

# Exercise 2 — Age Validator

# Ask the user for their age.

# If the user enters something that isn't a number, handle it.

# If age is below 0, raise a ValueError.

# Otherwise print the age.

try :
    age = int(input("Enter your age : "))
    if age <= 0:
        raise ValueError("Age cannot be negative or zero")
    else: 
        print(age)
except ValueError as e:
    print("Invalid input",e)

# Exercise 3 — List Access

# Create:

# numbers = [10, 20, 30, 40, 50]

# Ask the user for an index.

# Print the corresponding value.

# Handle:

# ValueError
# IndexError

numbers = [10, 20, 30, 40, 50]
try: 
    user = int(input("Enter an index: "))
    print(numbers[user])
except ValueError:
    print("Invalid input")
except IndexError:
    print("Index not existed")

# Exercise 4 — Profile File

# Ask the user for:

# Name
# Age
# Career goal

# Save the information to:

# profile.txt

# Example:

# Name: Janet
# Age: 22
# Career Goal: Software Engineer

# Then read the file and display it.
try: 
    name = input("Enter your name : ")
    age = int(input("Enter your age : "))
    goal = input("Enter your goal : ")
    with open("profile.txt","a") as file:
        file.write(f"Name : {name}\n")
        file.write(f"Age : {age}\n")
        file.write(f"Career Goal : {goal}\n")
    print("Saved successfully\n")
    with open("profile.txt","r") as file:
        content = file.read()
        print(content)
except ValueError:
    print("Invalid input check correctly")\

# Exercise 5 — Simple Notes App

# Create:

# 1. Add Note
# 2. View Notes
# 3. Exit

# If the user selects 1:

# → Ask for a note
# → Append it to notes.txt

# If the user selects 2:

# → Read and display the notes.

# If the user selects 3:

# → Exit.

print("===================== Simple Notes App =====================")
while True:
    print("1. Add Note")
    print("2. View Notes")
    print("3. Exit")
    try:
        user = int(input("Enter what to do : "))
        if user == 1:
            notes = input("Enter your notes : ")
            with open("notes.txt","a") as file:
                file.write(notes + "\n")
            print("Saved Successfully")
        
        elif user == 2:
            try:
                with open("notes.txt","r") as file:
                    print("============== Your Notes ==============")
                    content = file.read().strip()
                    print(content)
            except FileNotFoundError :
                print("Notes doesn't exist.Create one first.")
            
        elif user == 3:
            print("Good BYE!")
            break
    
        else:
            print("Invalid choice. Please enter between 1,2 and 3.")
        
    except ValueError:
        print("Please enter a valid number.")


# Exercise 6 — Calculator Module

# Create:

# calculator.py

# Put functions inside it:

# add()
# subtract()
# multiply()
# divide()

# Then create:

# main.py

# Import your calculator module and use the functions.



# Exercise 7 — Utility Module

# Create:

# utils.py

# Put these functions inside:

# is_even()
# is_prime()
# find_max()

# Then import them into:

# main.py

# and test them.