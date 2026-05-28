def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

def sum_of_digits(num):
    if num == 0:
        return 0
    else:
        return num % 10 + sum_of_digits(num // 10)

print(f"Factorial of 0: {factorial(0)}")
print(f"Factorial of 5: {factorial(5)}")
print(f"Factorial of 10: {factorial(10)}")
print(f"Sum of digits of 123: {sum_of_digits(123)}")
print(f"Sum of digits of 182: {sum_of_digits(182)}")

print(182 / 5)
print(182 // 5)
print(182 % 5)