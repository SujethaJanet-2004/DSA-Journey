import calculator
import utils 

add = calculator.add(10,5)
sub = calculator.subtract(10,5)
mul = calculator.multiply(10,5)
div = calculator.divide(10,5)

print(f"The result of addition is : {add}")
print(f"The result of subtraction is : {sub}")
print(f"The result of multiplication is : {mul}")
print(f"The result of division is : {div:.2f}")

even = utils.is_even(24)
prime = utils.is_prime(11)
print(even)
print(prime)

numbers = [10,20,30,50,40]

maximum = utils.find_max(numbers)
print(maximum)