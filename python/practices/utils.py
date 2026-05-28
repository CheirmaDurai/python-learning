def is_even(num):
    return num % 2 == 0

def safe_divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    else:
        return a / b