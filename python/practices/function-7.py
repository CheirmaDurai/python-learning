import utils

def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

print(f"Fibonacci of 0: {fibonacci(0)}")
print(f"Fibonacci of 1: {fibonacci(1)}")
print(f"Fibonacci of 5: {fibonacci(5)}")
print(f"Fibonacci of 10: {fibonacci(10)}")

print(f"Is 10 even? {utils.is_even(10)}")
print(f"Is 11 even? {utils.is_even(11)}")
print(f"Safe divide 10 by 2: {utils.safe_divide(10, 2)}")
print(f"Safe divide 10 by 0: {utils.safe_divide(10, 0)}")