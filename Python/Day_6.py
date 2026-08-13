# Exercise - 1

numbers = [10, 20, 30, 40, 50]
print(numbers[0])
print(numbers[-1])
numbers[2] = 100
numbers.append(60)
numbers.insert (1,15)
numbers.remove(20)
print(numbers)
print(len(numbers))

# Exercise - 2

numbers = [10, 25, 30, 45, 50, 63]
for number in numbers:
    if number % 2 == 0:
        print(number)

# Exercise - 3

numbers = [10, 20, 30, 40, 50]
total = 0
for number in numbers :
    total += number
print(total)

# Exercise - 4

numbers = [10, 45, 22, 89, 34]
maximum = numbers[0]
for number in numbers:
    if number > maximum:
        maximum = number
print(maximum)

# Exercise - 5

numbers = [1, 2, 2, 3, 4, 4, 5, 5]

new = set(numbers)
print(new)

new_1 = list(new)
print(new_1)

student = {
    "name": "Janet",
    "age": 22,
    "cgpa": 8.5,
    "city": "Pollachi"
}

print(student["name"])
student["age"] = 26
student["goal"] = "Software Engineer"
for key, value in student.items():
    print(f"{key} : {value}")
if "cgpa" in student:
    print("Exists")
else:
    print("Does not exist")
    
print(student.get("email"))

# Exercise - 7

numbers = [1, 2, 2, 3, 1, 2, 4, 3, 2]

frequency = {}

for number in numbers:
    if number in frequency:
        frequency[number] += 1
    else:
        frequency[number] = 1
print(frequency)

# Exercise - 8

# A

# Store exam marks where order matters.

# If order matters we should use lists built in collection method

# B

# Store unique programming languages.

# If uniquity matters use set it removes the duplicates

# C

# Store employee ID → employee name.

# For this key and value method to store data we use dictionary 

# D

# Store a fixed (x, y) coordinate.

# For a fixed number we use tuple as it is immutable

# E

# Check whether you've already seen a number.

# To check this we use memership operators such as in 