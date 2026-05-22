import re

i = 1
while i <= 10:
    print(f"Current value of i: {i}")
    i += 1

pattern = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$"
while not re.match(pattern, input("Enter the password: ")):
    print("Password is weak. It must be at least 8 characters long and include uppercase letters, lowercase letters, and digits.")

print("Password is strong.")

numbers = input("Enter numbers to display in reverse order:")
i = 0
while i < len(numbers):
    print(numbers[len(numbers) - 1 - i])
    i += 1