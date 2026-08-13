# Exercise - 1

class Student:
    def __init__(self,name,age,cgpa):
        self.name = name
        self.age = age
        self.cgpa = cgpa
        
    def information(self):
        return self.name, self.age, self.cgpa
student_1 = Student("Janet", 22, 8.5)
student_2 = Student("Ridha", 22, 9.0)
student_3 = Student("Dharani", 23, 8.8)
print(student_1.information())
print(student_2.information())
print(student_3.information())

# Exercise - 2

# Almost same as exercise 1

# Exercise 3

class Student:
    def __init__(self,name,age,cgpa):
        self.name = name
        self.age = age
        self.cgpa = cgpa
        
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"CGPA: {self.cgpa}")
student_1 = Student("Janet", 22, 8.5)
student_1.display_info()

# Exercise - 4

class Student:
    def __init__(self,cgpa):
        self.cgpa = cgpa
    def get_grade(self):
        if self.cgpa >= 8.5:
            return "A"
        elif self.cgpa >= 7.0:
            return "B"
        elif self.cgpa >= 6.0:
            return "C"
        else:
            return "D"
student_1 = Student(5)
print(student_1.get_grade())

# Exercise -5

class BankAccount:
    def __init__(self,account_holder,balance):
        self . account_holder = account_holder
        self . balance = balance
    def deposit(self,amount):
        self.balance += amount

    def withdraw(self,amount):
          if amount <= self.balance:
              self.balance -= amount
          else:
               print("Insufficient balance")

    def display_balance(self):
        print(f"Account holder: {self.account_holder}")
        print (f"Balance: {self.balance}")

my_account = BankAccount("Janet", 2000)
my_account.display_balance()
my_account.deposit(2000)
my_account.withdraw(200)
my_account.display_balance()

# Exercise - 6

class Animal:
    def eat(self):
        print("Animal is eating")

class Dog(Animal):
    def bark(self):
        print("Dog is barking ! Woof! Woof!")

dog = Dog()
dog.eat()
dog.bark()

# Exercise - 7

class Animal:
    def sound(self):
        print("Animal Sound")

class Dog(Animal):
    def sound(self):
        print("Bark")

class cat(Animal):
    def sound(self):
        print("Meow")

dog = Dog()
cat = cat()
dog.sound()
cat.sound()


