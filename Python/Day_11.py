# Exercise 1

# Write a program that:

# takes an integer
# prints "Even" if even
# prints "Odd" otherwise

# Test:

# Input: 24
# Output: Even
# Input: 17
# Output: Odd

n = int(input("Enter your number : "))
if n % 2 == 0:
    print("Even")
else:
    print("Odd")

# Exercise 2

# Count the number of digits without converting the number to a string.

# Test:

# 5382 → 4
# 7 → 1
# 100000 → 6
# 0 → 1

try : 

    n = int(input("Enter the number : "))
    count = 0
    if n == 0:
        count = 1
    else:
        while n > 0:
            n = n //10
            count += 1
    print(count)

except ValueError:
    print("Enter a valid input.")

# Exercise 3

# Calculate the sum of digits.

# Examples:

# Input: 5382
# Output: 18
# Input: 12345
# Output: 15
# Input: 9001
# Output: 10

try : 

    n = int(input("Enter the number : "))
    sum = 0
    while n  > 0:
        digit = n % 10
        sum +=  digit
        n = n//10
    print(sum)

except ValueError:
    print("Enter a valid input.")

# Exercise 4

# Find the product of all digits.

# Examples:

# 234 → 24
# 1234 → 24
# 505 → 0

try : 

    n = int(input("Enter the number : "))
    mul = 1
    while n  > 0:
        digit = n % 10
        mul *=  digit
        n = n//10
    print(mul)

except ValueError:
    print("Enter a valid input.")

# Exercise 5

# Reverse a number without converting it to a string.

# Test:

# 1234 → 4321
# 987 → 789
# 500 → 5

try : 

    n = int(input("Enter the number : "))
    rev =  0
    while n  > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n = n//10
    print(rev)

except ValueError:
    print("Enter a valid input.")

# Exercise 6

# Check whether a number is a palindrome.

# Examples:

# 121 → Palindrome
# 1221 → Palindrome
# 123 → Not Palindrome
# 10 → Not Palindrome 

try:
    n = int(input("Enter a number : "))
    og_n = n
    rev = 0
    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n = n// 10
        
    
    if og_n == rev :
        print("Palindrome")
    else:
        print("Not a Palindrome")
        
except ValueError:
    print("Enter a valid input.")

# Exercise 7

# Ask the user for:

# a number
# a digit to search for

# Then count how many times that digit occurs.

# Example:

# Number: 122333
# Digit: 3

# Output: 3

try:
    n = int(input("Enter a number : "))
    check = int(input("Enter a digit to search for : "))
    count = 0
    if n == 0:
        count = 1
    while n > 0:
        digit = n % 10
        if digit == check:
            count += 1
        n = n//10
     
    print(count)
        
except ValueError:
    print("Enter a valid input.")

# Exercise 8

# Find:

# first digit
# last digit

# Examples:

# 5382
# First: 5
# Last: 2
# 76421
# First: 7
# Last: 1

try:
    n = int(input("Enter a number : "))
    digit = n % 10
    while n >= 10:
        n = n// 10
    print(digit)
    print(n)
              
except ValueError:
    print("Enter a valid input.")

# Exercise 9

# Write a program that repeatedly removes the last digit and prints each intermediate number.

# For:

# 5382

# Expected:

# 538
# 53
# 5
# 0

try:
    n = int(input("Enter a number : "))
    while n > 0:
        n = n // 10
        print(n)
        
except ValueError:
    print("Enter a valid input.")

# Exercise 10

# Check whether a number is an Armstrong number.

# Test:

# 153 → Armstrong
# 370 → Armstrong
# 407 → Armstrong
# 123 → Not Armstrong 

try:
    n = int(input("Enter a number : "))
    og_n = n
    count = 0
    
    while n > 0:
        count += 1
        n = n // 10
        
    n = og_n
    sum_digits = 0
    
    while n > 0:
        digit = n % 10
        sum_digits += digit ** count
        n = n // 10
        
        
    if og_n == sum_digits:
        print("Armstrong")
    else:
        print("Not Armstrong")
        
except ValueError:
    print("Enter a valid input.")

