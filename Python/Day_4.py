# Conditions and loops

# Exercise - 1

for i in range(1,21):
    print(i)

# Exercise - 2

for i in range(10,0,-1):
    print(i)

# Exercise - 3

for i in range(1,51):
    if i % 2 == 0:
        print(i)

# Exercise - 4

total = 0
for i in range(1,101):
    total += i
print(total)

# Exercise - 5

n = int(input("Enter the number to check: "))
count = 0
for i in range(1,n+1):
    if i % 3 == 0:
        count += 1
print(count)

# Exercise - 6

n = int(input("Enter the number for multiplication table: "))
for i in range(1,11):
    mul = i * n
    print(f"{i} * {n} = ",mul)

# Exercise - 7

n = 1
while n <= 5 :
    print(n)
    n += 1

# Exercise - 8

for i in range(1,101):
    if i % 3 == 0 and i % 7 == 0:
        print(i)
        break

# Exercise - 9

for i in range(3):
    for j in range(2):
        print(i,j)