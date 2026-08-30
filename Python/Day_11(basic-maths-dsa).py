# Part - 1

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
        if check == 0:
            count += 1
        else:
            count = 0
            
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
    print(n)
    print(digit)
              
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

# Part - 2

# Exercise 1 — Divisibility

# Take two integers from the user.

# Determine whether the first number is divisible by the second.

# Example:

# Enter number: 20
# Enter divisor: 5

# 20 is divisible by 5

# Test:

# 20, 5 → divisible
# 20, 3 → not divisible
# 100, 10 → divisible
# 17, 4 → not divisible
# Edge case

# What happens if the second number is 0?

# Don't let the program crash.

try : 
    n = int(input("Enter number : "))
    divisor = int(input("Enter divisor : "))
    
    if n % divisor == 0:
        print(f"{n} is divisible by {divisor}")
    else:
        print(f"{n} is not divisible by {divisor}")
   
except ZeroDivisionError:
    print("Cannot be divisible by zero")
except ValueError:
    print("Enter a valid input.")

# Exercise 2

# Print all factors of a number.

# Example:

# Input: 12

# Output:
# 1
# 2
# 3
# 4
# 6
# 12

# Test:

# 18 → 1, 2, 3, 6, 9, 18
# 7 → 1, 7
# 10 → 1, 2, 5, 10

n = int(input("Enter a number : "))
for i in range(1,n + 1):
    if n % i == 0:
        print(i)

# Exercise 3

# Count the number of factors.

# Examples:

# 12 → 6
# 7 → 2
# 10 → 4
# 1 → 1

n = int(input("Enter a number : "))
count = 0
for i in range(1,n + 1):
    if n % i == 0 :
        count += 1
print(count)

# Exercise 4

# Find the sum of all factors.

# Examples:

# 12 → 28
# 10 → 18
# 6 → 12

n = int(input("Enter a number : "))
add = 0
for i in range(1,n + 1):
    if n % i == 0:
        add += i
print(add)

# Exercise 5 — Prime Check

# Write a program that determines whether a number is prime.

# Test:

# 2 → Prime
# 3 → Prime
# 7 → Prime
# 11 → Prime
# 1 → Not Prime
# 4 → Not Prime
# 9 → Not Prime
# 15 → Not Prime

n = int(input("Enter a number : "))
if n <= 1:
    print("Not Prime")
else:
    for i in range(2,n):
        if n % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")

# Exercise 6

# Ask for:

# start
# end

# Then count how many prime numbers exist in that range.

# Examples:

# 1–10 → 4
# 1–20 → 8
# 10–20 → 4

start = int(input("Enter a start range : "))
end = int(input("Enter a end range : "))
count = 0
if start <= 1:
    start = 2
for n in range(start,end + 1):
    for i in range(2,n):
        if n % i == 0:
            break
    else:
        count += 1
print(count)

# Exercise 7 — Print Prime Factors

# Given a number, print its prime factors.

# Examples:

# 12 → 2, 3
# 18 → 2, 3
# 60 → 2, 3, 5
# 100 → 2, 5

n = int(input("Enter a number : "))
factors = []
divisor = 2
while n > 1:
    if n % divisor == 0 :
        if divisor not in factors:
            factors.append(divisor)
        n //= divisor
    else:
        divisor += 1
print(factors)

# Exercise 8 — Prime Factorization

# Print the complete prime factorization.

# Examples:

# 12 → 2 × 2 × 3
# 18 → 2 × 3 × 3
# 60 → 2 × 2 × 3 × 5
# 100 → 2 × 2 × 5 × 5

n = int(input("Enter a number : "))
factors = []
divisor = 2
while n > 1:
    if n % divisor == 0:
        factors.append(divisor)
        n //= divisor 
    else:
        divisor += 1
print(factors)

# Exercise 9 — Efficient Factor Finding

# Rewrite your factor-printing program so that it checks only up to:

# √n

# You'll need:

# import math
# math.sqrt(n)

import math
n = int(input("Enter a number : "))
factors = []
num = int(math.sqrt(n))
for i in range(1,num + 1):
    if n % i == 0:
        pair = n // i
        factors.append((i,pair))
print(factors)

# Exercise 10 — Optimize is_prime()

# Take the basic is_prime() function you wrote earlier.

# Change it so that it only checks possible divisors up to:

# √n

# Then test:

# 2 → Prime
# 7 → Prime
# 37 → Prime
# 49 → Not Prime
# 97 → Prime
# 100 → Not Prime

import math
def is_prime(n):
    if n <= 1:
        print("Not Prime")
        return
    num = int(math.sqrt(n))
    for i in range(2,num + 1):
        if n % i == 0:
            print("Not Prime")
            return
 
    print("Prime")

n = int(input("Enter a number : "))  
is_prime(n)

# Part - 3

# Exercise 1 — Find GCD Using Factors

# Write a program that takes two numbers and finds their GCD.

# Example:

# Input:
# 12
# 18

# Output:
# GCD = 6

# Test:

# 20, 30 → 10
# 15, 25 → 5
# 7, 13 → 1  

num_1 = int(input("Enter number 1 : "))
num_2 = int(input("Enter number 2 : "))

factors_1 = []
factors_2 = []

for i in range(1,num_1 + 1):
    if num_1 % i == 0:
        factors_1.append(i)

for i in range(1,num_2 + 1):
    if num_2 % i == 0:
        factors_2.append(i)
        
gcd = 1 
        
for num in factors_1:
    if num in factors_2:
        if num > gcd:
            gcd = num
            
print(gcd)

# Exercise 2 — Euclidean Algorithm

# Implement GCD using the Euclidean algorithm.

# Test:

# 48, 18 → 6
# 54, 24 → 6
# 20, 8 → 4
# 17, 5 → 1

num_1 = int(input("Enter number 1 : "))
num_2 = int(input("Enter number 2 : "))

a = num_1
b = num_2

while b != 0:
    remainder = a % b
    a = b
    b = remainder
    
print(a)

# Exercise 3

# Find the GCD of three numbers.

# Test:

# 12, 18, 30 → 6
# 24, 36, 60 → 12
# 7, 14, 21 → 7

num_1 = int(input("Enter number 1 : "))
num_2 = int(input("Enter number 2 : "))
num_3 = int(input("Enter number 3 : "))

a = num_1
b = num_2

while b != 0:
    remainder = a % b
    a = b
    b = remainder
    
gcd_a_b = a 

a = gcd_a_b
b = num_3

while b != 0:
    remainder = a % b 
    a = b 
    b = remainder 
    
final_gcd = a 

print(final_gcd)

# Exercise 4 — Find LCM

# Write a program that finds the LCM of two numbers.

# Example:

# 4, 6 → 12

# Test:

# 5, 10 → 10
# 3, 7 → 21
# 8, 12 → 24 

num_1 = int(input("Enter number 1 : "))
num_2 = int(input("Enter number 2 : "))

if num_1 > num_2 :
    current = num_1
else:
    current = num_2
    
while True:
    if current % num_1 == 0 and current % num_2 == 0:
        lcm = current
        break
    else:
        current += 1

print(lcm)


# Exercise 5 — LCM Using GCD

# Use:

# LCM = (a × b) / GCD

# Test:

# 12, 18 → 36
# 4, 6 → 12
# 15, 20 → 60

num_1 = int(input("Enter number 1 : "))
num_2 = int(input("Enter number 2 : "))

a = num_1
b = num_2

while b != 0:
    remainder = a % b
    a = b
    b = remainder
    
gcd = a

lcm = (num_1 * num_2) // gcd

print(lcm)

# Exercise 6

# Write a function that accepts multiple numbers and finds their GCD.

# For example:

# numbers = [24, 36, 60, 72]

# Test:

# [24, 36, 60, 72] → 12
# [15, 25, 35] → 5
# [7, 14, 21] → 7

def gcd(numbers):
    
    if not numbers:
        return 0
        
    gcd = numbers[0]
    
    for num in numbers[1:]:
        a = gcd
        b = num
        
        while b != 0:
            remainder = a % b
            a = b
            b = remainder
            
        gcd = a 
        
    return gcd
    
numbers = list(map(int,input("Enter numbers eparated bu comma : ").split(",")))
print(gcd(numbers))    

# Final Challenge

# Build one small program that takes two positive integers and calculates:

# Number 1: 48
# Number 2: 18

# GCD: 6
# LCM: 144

# Your program must:

# Find GCD using Euclidean Algorithm
# Find LCM using the GCD result
# Handle invalid input
# Don't use math.gcd() or math.lcm() 

try : 
    num_1 = int(input("Enter number 1 : "))
    num_2 = int(input("Enter number 2 : "))
    
    a = num_1
    b = num_2
    
    while b != 0:
        remainder = a % b 
        a = b 
        b = remainder
        
    gcd = a
        
    print(f"GCD of numbers are : {gcd}")
    
    lcm = (num_1 * num_2) // gcd
    
    print(f"LCM of numbers are : {lcm}")
    
except ValueError:
    print("Please enter a valid input.")

# Part - 4

# Exercise 1 — Factorial

# Take n from the user and calculate n!.

# Test:

# 5 → 120
# 4 → 24
# 1 → 1
# 0 → 1

n = int(input("Enter a number o find factorial : "))
fact = 1
for i in range(2,n + 1):
    fact *= i
print(fact)

# Exercise 2

# Write a recursive function:

# factorial(n)

# Test:

# 5 → 120
# 0 → 1 

def factorial(n):
    if n < 0 :
        return None
        
    if n == 0 or n ==1:
        return 1
    
    return n * factorial(n-1)
    
n=int(input("Enter a number : "))
result = factorial(n)
print(result)

# Exercise 3

# Write a program to calculate:

# 1 + 2 + 3 + ... + n

# Test:

# 5 → 15
# 10 → 55
# 100 → 5050

n = int(input("Enter a number : "))
add = 0
for i in range(n+1):
    add += i
print(add)

# Exercise 4

# Implement the same problem using the formula.

def natural_numbers(n):
    if n <= 0:
        return 0
        
    return n * (n+1) // 2
    

n = int(input("Enter a number : "))

result = natural_numbers(n)
print(result)

# Exercise 5

# Calculate the sum of squares using a loop.

# Test:

# 3 → 14
# 5 → 55

# Then implement it using the formula.

n = int(input("Enter a number : "))

add = 0

for i in range(n+1):
    square = i * i
    add += square
print(add)


def square(n) :
    if n <= 0:
         return 0
         
    return n * (n+1) * (2 * n + 1) //6

n = int(input("Enter a number : "))
result = square(n)
print(result)


# Exercise 6

# Calculate the sum of cubes:

# Using a loop
# Using the formula

# Test:

# 3 → 36
# 4 → 100

n = int(input("Enter a number : "))
add = 0
for i in range(n + 1):
    cube = i * i * i
    add += cube
print(add)


def cube(n):
    if n <= 0:
        return 0
    
    return (n * (n+ 1) // 2) **2

n = int(input("Enter a number : "))
result = cube(n)
print(result)

# Exercise 7

# Print the first n Fibonacci numbers.

# Example:

# Input: 7

# Output:
# 0 1 1 2 3 5 8

# Use a loop and two variables.

n = int(input("Enter range : "))
if n <= 0 :
    print("Enter positive integers")
elif n == 1:
    print("0") 
else: 
    a = 0
    b = 1
    print(a,end=" ")
    print(b,end=" ")
    for i in range(n-2):
        add = a + b 
        print(add,end=" ")
        a = b 
        b = add 

# Exercise 8

# Find the nth Fibonacci number using a loop.

# Use this indexing:

# F(0) = 0
# F(1) = 1

# Test:

# 0 → 0
# 1 → 1
# 2 → 1
# 5 → 5
# 10 → 55 

n = int(input("Enter a number : "))
if n <= 0:
    result = 0
elif n == 1:
    result = 1
else:
    a = 0
    b = 1
    for i in range(2,n+1):
        add = a + b 
        a = b 
        b = add 
    result = b 
print(result)

# Exercise 9

# Write a recursive Fibonacci function.

# Test:

# fib(5) → 5
# fib(7) → 13 

def fib(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib(n-1) + fib(n-2)
        
n = int(input("Enter a number : "))
result = fib(n)
print(result)

# Exercise 10

# Calculate:

# base^power

# using a loop. Test:

# 2⁵ → 32
# 3⁴ → 81
# 5³ → 125

# Also think about:

# 5⁰

# It should be:

# 1 

base = int(input("Enter a base number : "))
power = int(input("Enter a power number : "))
result = 1
for _ in range(power):
    result *= base 
print(result) 

# Exponentiation by squaring 

def calc_power(base,power):
    
    if power == 0:
        return 1

    half_calc = calc_power(base, power//2)
        
    if power % 2 == 0:
        return half_calc * half_calc
    else:
        return base * half_calc * half_calc
        
base = int(input("Enter a base number : "))
power = int(input("Enter a power number : "))
result = calc_power(base,power)
print(result)

# Exercise 11

# Given:

# first term = 2
# difference = 3
# n = 5

# Find the 5th term.

# Then write a program that calculates the nth term of an AP.

# Test:

# a = 2, d = 3, n = 5 → 14
# a = 10, d = -2, n = 5 → 2 

def ap(a,d,n):
    return a + (n-1) * d 
    
a = int(input("Enter 1st term : "))
d = int(input("Enter difference : "))
n = int(input("Enter position : "))

result = ap(a,d,n)
print(result)

# To print all the sequence till n 

def ap(a,d,n):
    sequence = []
    for i in range(n+1):
        term = a + i * d
        sequence.append(term)
    last = sequence[-1]
    return last, sequence
a = int(input("Enter 1st term : "))
d = int(input("Enter difference : "))
n = int(input("Enter position : "))

result = ap(a,d,n)
print(result)


# Exercise 12

# Calculate the sum of the first n terms of an AP.

# Test:

# a=2, d=3, n=5 → 40
# a=5, d=2, n=4 → 32 

def sum_ap(a,d,n):
    return (n/2) *(2*a + ((n-1)*d))
    
a = int(input("Enter 1st term : "))
d = int(input("Enter difference : "))
n = int(input("Enter position : "))

result = sum_ap(a,d,n)
print(int(result))

# To print all the sequence till n 

def sum_ap(a,d,n):
    sequence = []
    # To find the no of n terms
    for i in range(n+1):
        term = a + i * d
        sequence.append(term)
    
    total_sum = (n/2) *(2*n + ((n-1)*d))
    return int(total_sum),sequence
    
a = int(input("Enter 1st term : "))
d = int(input("Enter difference : "))
n = int(input("Enter position : "))

result = sum_ap(a,d,n)
print(result)

# Exercise 13

# Find the nth term of a GP.

# Test:

# a=2, r=2, n=5 → 32
# a=3, r=3, n=4 → 81 

def gp(a,r,n):
    return a*(r**(n-1))
    
a = int(input("Enter 1st term : "))
r = int(input("Enter a common ratio : "))
n = int(input("Enter position : "))
result = gp(a,r,n)
print(result)

# To print all the sequence till n 

def gp(a,r,n):
    sequence = []
    for i in range(n):
        term = a*(r**i)
        sequence.append(term)
    last = sequence[-1]
    return last,sequence
    
a = int(input("Enter 1st term : "))
r = int(input("Enter a common ratio : "))
n = int(input("Enter position : "))
result = gp(a,r,n)
print(result)

# Exercise 14

# Calculate the sum of the first n terms of a GP.

# Test:

# a=2, r=2, n=4 → 30
# a=3, r=3, n=3 → 39 

def sum_gp(a,r,n):
    if r == 1:
        return n * a
    return int(a*((r**n)-1)/(r-1))
a = int(input("Enter 1st term : "))
r = int(input("Enter a common ratio : "))
n = int(input("Enter position : "))
result = sum_gp(a,r,n)
print(result)

# To print all the sequence till n 

def sum_gp(a,r,n):
    if r == 1:
        return n * a
    sequence = []
    for i in range(n):
        term = a*(r**i)
        sequence.append(term)
    total_sum = a*((r**n)-1)/(r-1)
    return int(total_sum),sequence
a = int(input("Enter 1st term : "))
r = int(input("Enter a common ratio : "))
n = int(input("Enter position : "))
result = sum_gp(a,r,n)
print(result)

#  Part - 5

# Exercise 1

# Write a program that takes a number and prints whether it is divisible by:

# 2
# 3
# 5
# 10

# Example:

# Input: 30

# Divisible by 2
# Divisible by 3
# Divisible by 5
# Divisible by 10

n = int(input("Enter a number : "))
if n <= 0:
    print("Enter a postive integer")
else: 
    if n % 2 == 0:
        print("Divisible by 2")
    if n % 3 == 0:
        print("Divisible by 3")
    if n % 5 == 0:
        print("Divisible by 5")
    if n % 10 == 0:
        print("Divisible by 10")

# Exercise 2

# Without running Python, determine:

# 27 % 5 - 2
# 38 % 7 - 3
# 100 % 9 - 1
# 45 % 10 - 5
# 19 % 4 - 3

# Then verify your answers with Python.

# Exercise 3

# Without converting to a string, find:

# last digit
# last two digits 

n = int(input("Enter a number : "))
last_digit = n % 10
last_two_digit = n % 100
print(last_digit)
print(last_two_digit)

# Exercise 4 — Last Digit of a Power

# Find the last digit of:

# 2^10
# 3^7
# 7^5
# 9^20 

base = int(input("Enter a base number : "))
power = int(input("Enter a power number : "))
reduced_exponent = power % 4
if reduced_exponent == 0:
    reduced_exponent = 4
    
last_digit = ((base % 10)** reduced_exponent) % 10

print(last_digit)



base = int(input("Enter a base number : "))
power = int(input("Enter a power number : "))
cycle = []
current_last_digit = base % 10
while current_last_digit not in cycle :
    cycle.append(current_last_digit)
    current_last_digit = (current_last_digit * base) % 10
    
print(f"The repeating cycle : {cycle}")

cycle_length = len(cycle)

index = (base - 1) % cycle_length

final_last_digit = cycle[index]

print(final_last_digit)

# Exercise 5

# Calculate the following both ways:

# (27 + 38) % 7

# First:

# (27 + 38) % 7

# Then:

# ((27 % 7) + (38 % 7)) % 7  

def modulo(a,b,m):
    method_1 =  (a+b) % m 
    method_2 = ((a % m)+(b % m)) % m 
    return method_1, method_2
    

a = int(input("Enter a : "))
b = int(input("Enter b : "))
m = int(input("Enter modulo number : "))
result_1, result_2 = modulo(a,b,m)
print(result_1)
print(result_2)

# Exercise 6

# Verify:

# (123 × 456) % 7

# using:

# Method 1

# Calculate the product first.

# Method 2

# Calculate:

# ((123 % 7) * (456 % 7)) % 7 

def modulo(a,b,m):
    method_1 =  (a*b) % m 
    method_2 = ((a % m)*(b % m)) % m 
    return method_1, method_2
    

a = int(input("Enter a : "))
b = int(input("Enter b : "))
m = int(input("Enter modulo number : "))
result_1, result_2 = modulo(a,b,m)
print(result_1)
print(result_2)

# Exercise 7 — Modular Power

# Write a function:

# power_mod(base, exponent, modulus)

# that calculates:

# (base^exponent) % modulus

# For now, start with the simple loop approach.

def power_mod(base, exponent, mod):
    result = 1
    for _ in range(exponent):
        result = (result * base) % mod
        
    return result
    
base = int(input("Enter a base number : "))
exponent = int(input("Enter a exponent number : "))
mod = int(input("Enter a modulus number : "))
solution = power_mod(base, exponent, mod)
print(solution)

# Exponentiation by squaring 

def power_mod(base, exponent, mod):
    if exponent == 0:
        return 1
        
    half_calc = power_mod(base, exponent//2, mod) 
    
    if exponent % 2 == 0:
        return (half_calc * half_calc) % mod 
    else:
        return (base * half_calc * half_calc) % mod 
        
base = int(input("Enter a base number : "))
exponent = int(input("Enter a exponent number : "))
mod = int(input("Enter a modulus number : "))
solution = power_mod(base, exponent, mod)
print(solution)

# Exercise 8 — Trailing Zeros in Factorial

# Write a program that calculates the number of trailing zeros in:

# n!

# without calculating the factorial itself.

# Test:

# 5 → 1
# 10 → 2
# 25 → 6
# 50 → 12
# 100 → 24 

def trailing_zeros(n):
    if n < 5:
        return 0
        
    zeros = 0
    
    while n >= 5:
        n = n // 5
        zeros += n 
        
    return zeros 
    
n = int(input("Enter a number : "))


result = trailing_zeros(n)
print(result)

# Part - 6

# Exercise 1

# Check whether a number is a Perfect Number.

# Test:

# 6 → Perfect
# 28 → Perfect
# 12 → Not Perfect
# 10 → Not Perfect

n = int(input("Enter a number : "))
total = 0
for i in range(1,n):
    if n % i == 0:
        total += i 
        
if total == n:
    print("Perfect")
else:
    print("Not Perfect")

# Exercise 2

# Check whether a number is a Strong Number.

# Test:

# 145 → Strong
# 2 → Strong
# 123 → Not Strong 

n = int(input("Enter a number : "))
og_num = n
total = 0
while n > 0:
    digit = n % 10
    fact = 1
    for i in range(2,digit + 1):
        fact *= i 
    total += fact 
    n = n//10

if total == og_num:
    print("Strong")
else:
    print("Not Strong")

# Exercise 3

# Check whether a number is Harshad.

# Test:

# 18 → Harshad
# 21 → Harshad
# 19 → Not Harshad
# 23 → Not Harshad 

n = int(input("Enter a number : "))
og_num = n
total = 0
while n > 0:
    digit = n % 10
    total += digit
    n = n // 10
if og_num % total == 0:
    print("Harshad")
else:
    print("Not Harshad") 

# Exercise 4

# Check whether a number is a perfect square.

# Test:

# 25 → Perfect Square
# 36 → Perfect Square
# 50 → Not Perfect Square
# 1 → Perfect Square 

n = int(input("Enter a number : "))
square = n**0.5
if square % 1 == 0:
    print("Perfect Square")
else:
    print("Not Perfect Square")

# Exercise 5

# Check whether a number is a perfect cube.

# Test:

# 8 → Perfect Cube
# 27 → Perfect Cube
# 64 → Perfect Cube
# 50 → Not Perfect Cube 

n = int(input("Enter a number : "))
cube = round(n ** (1/3))
if cube ** 3 == n:
    print("Perfect Cube")
else:
    print("Not Perfect Cube") 

# Exercise 6

# Check whether a number is Happy.

# Test:

# 19 → Happy
# 1 → Happy
# 2 → Not Happy
# 7 → Happy

n = int(input("Enter a number : "))
og_n = n 
seen = set()
while n != 0 and n not in seen:
    seen.add(n)
    total = 0
    while n > 0:
        digit = n % 10
        square = digit*digit
        total += square
        n = n//10
    n = total
if n == 1:
    print("Happy")
else:
    print("Not Happy")

# Exercise 7

# Check whether a number is a Prime Palindrome.

# Test:

# 2 → Prime Palindrome
# 7 → Prime Palindrome
# 131 → Prime Palindrome
# 121 → Not Prime Palindrome
# 123 → Not Prime Palindrome 

def is_prime(n):
    if n <= 1:
        return False
    else:
        for i in range(2,n):
            if n % i == 0:
                return False
                break
        else:
            return True
            
def is_palindrome(n):
    og_n = n
    rev = 0
    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n = n // 10
    return og_n == rev 
n = int(input("Enter a number : "))

if is_prime(n) and is_palindrome(n):
    print("Prime Palindrome")
else:
    print("Not Prime Palindrome") 

# Exercise 8

# Check whether a number belongs to the Fibonacci sequence.

# Test:

# 0 → Fibonacci
# 1 → Fibonacci
# 8 → Fibonacci
# 21 → Fibonacci
# 34 → Fibonacci
# 20 → Not Fibonacci 

def fib(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib(n-1) + fib(n-2)

n = int(input("Enter a number : "))

i = 0
while fib(i) < n:
    i += 1
        
if fib(i) == n:
    print("Fibonacci")
else:
    print("Not Fibonacci") 

# Exercise 9

# Implement the Sieve of Eratosthenes.

# Input:

# 20

# Output:

# 2 3 5 7 11 13 17 19

# Test:

# 10 → 2 3 5 7
# 20 → 2 3 5 7 11 13 17 19
# 30 → 2 3 5 7 11 13 17 19 23 29 

# Exercise 10

# Print:

# *
# **
# ***
# ****
# *****

# Use nested loops.  

n = int(input("Enter no of rows to print pattern : "))
for row in range(n):
    for column in range(row+1):
        print("*",end=" ")
    print()

# Exercise 11

# Print:

# *****
# ****
# ***
# **
# * 

n = int(input("Enter no of rows to print pattern : "))
for row in range(n):
    for column in range(row):
        print("*",end=" ")
    print()

# Exercise 12

# Print a right-aligned triangle for n = 5 

n = int(input("Enter no of rows to print pattern : "))
for row in range(n):
    for col in range(row,n):
        print(" ",end=" ")
    for col in range(row + 1):
        print("*",end=" ")
    print()

# Exercise 13

# Print a pyramid for n = 5 

n = int(input("Enter no of rows to print pattern : "))
for row in range(n):
    for col in range(row,n):
        print(" ",end=" ")
    for col in range(row):
        print("*",end=" ")
    for col in range(row + 1):
        print("*",end=" ")
    print()

# Exercise 14

# Print:

# 1
# 12
# 123
# 1234
# 12345 

n = int(input("Enter no of rows to print pattern : "))
for row in range(1,n+1):
    for col in range(1,row + 1):
        print(col,end=" ")
    print()

# Exercise 15

# Print:

# 1
# 22
# 333
# 4444
# 55555 

n = int(input("Enter no of rows to print pattern : "))
for row in range(1,n+1):
    for col in range(1,row + 1):
        print(row,end=" ")
    print()

# Exercise 16

# Print Floyd's Triangle for 5 rows. 

n = int(input("Enter no of rows to print pattern : "))
number = 1
for row in range(1,n+1):
    for col in range(1,row + 1):
        print(number,end=" ")
        number += 1
    print() 

# Exercise 17

# Print a hollow square for n = 5.

# Expected:

# *****
# *   *
# *   *
# *   *
# ***** 

n = int(input("Enter no of rows to print pattern : "))
for row in range(1,n+ 1):
    for col in range(1,n + 1):
        if row == 1 or row == n or col == 1 or col == n:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print() 

# Exercise 18

# Print:

# A
# AB
# ABC
# ABCD
# ABCDE 

n = int(input("Enter no of rows to print pattern : "))
for row in range(n):
    for col in range(row + 1):
       print(chr(65+ col),end=" ")
    print() 



