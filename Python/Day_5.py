# Exercise - 1

def greet(name):
    print("Hello", name)
greet("Janet")

# Exercise - 2

def square(number):
    return number * number
result = square(6)
print(result)

# Exercise - 3

def maximum(a,b):
    if a >= b: 
        return a
    else:
        return b
result = maximum(10,50)
print(result)

# Exercise - 4

def is_even(number):
    if number % 2 == 0:
        return True
    else:
        return False
print(is_even(24))
print(is_even(13))

# Exercise - 5

vowels = "aeiouAEIOU"
def count_vowels(text):
    count = 0
    for ch in text:
        if ch in vowels:
            count += 1
    return count
print(count_vowels("banana"))
print(count_vowels("apple"))

# Exercise - 6

def reverse_word(text):
    rev_string = ""
    for ch in text:
        rev_string = ch + rev_string
    return rev_string
        
def is_palindrome(text):
    rev_text = reverse_word(text)
    if text == rev_text:
        return True
    else:
        return False
        
    
print(is_palindrome("banana"))
print(is_palindrome("madam"))

# Exercise - 7

def add(a,b):
    return a + b

def subtract(a,b):
    return a - b
    
def multiply(a,b):
    return a * b
    
def divide(a,b):
    if b == 0:
        return None
    return a / b

a = int(input("Enter a: "))
b = int(input("Enter b: "))
print(add(a,b))
print(subtract(a,b))
print(multiply(a,b))
print(divide(a,b))

# Exercise - 8

def square(number):
    return number * number
    
def square_and_double(number):
    sqr = square(number)
    result = sqr * 2
    return result

print(square_and_double(4))

    
