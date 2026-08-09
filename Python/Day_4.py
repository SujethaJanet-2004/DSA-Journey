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



# Strings


# Exercise - 1

word = input("Enter a word: ")
length =  len(word)
first_ch = word[0]
last_ch = word[-1]
print(f"Word: {word}")
print(f"Length: {length}")
print(f"First: {first_ch}")
print(f"Last: {last_ch}")

# Exercise - 2

string = input("Enter a string: ")
print(string[::-1])

# Exercise - 3

# Method - 1

word = input("Enter a word: ")
vowels = "a,e,i,o,u,A,E,I,O,U"
count =  0
for ch in word:
    if ch in vowels:
        count += 1
print(count)

# Method - 2

word = input("Enter a word: ")
vowels = "aeiouAEIOU"
count =  0
for i in range(len(word)):
    if word[i] in vowels:
        count += 1
print(count)

# Exercise - 4 

word = input("Enter a word: ")
character = input("Enter a character: ")
for ch in word:
    if ch == character:
        print("Character Found")
        break
else:
    print("Character Not Found")


# Exercise - 5

# Method - 1

word = input("Enter a word: ").lower()
if word == word[::-1]:
    print("Palindrome")
else:
    print("Not a Palindrome")


# Method - 2

word = input("Enter a word: ").lower()
rev_word = ""
for ch in word:
    rev_word = ch + rev_word
if word == rev_word:
    print("Palindrome")
else:
    print("Not a palindrome")


# Exercise - 6

string = "PythonProgramming"
count_1 = 0
count_2 = 0
for ch in string:
    if ch.isupper():
        count_1 += 1
    elif ch.islower():
        count_2 += 1
print(count_1)
print(count_2)

# Exercise - 7 

word = input("Enter a word: ")
new_word = ""
for ch in word: 
    if ch.isspace():
        continue
    new_word += ch
print(new_word)

