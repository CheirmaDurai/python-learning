class NegativeNumberError(ValueError):
    pass

def division(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Both a and b must be numbers")
    elif a < 0 or b < 0:
        raise NegativeNumberError("Both a and b must be non-negative")
    elif b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

try:
    number1 = int(input("Enter the first number: "))
    number2 = int(input("Enter the second number: "))
    result = division(number1, number2)
    print(f"Result: {result}")

except TypeError as e:
    print(f"TypeError: {e}")
except NegativeNumberError as e:
    print(f"NegativeNumberError: {e}")
except ValueError as e:
    print(f"ValueError: {e}")