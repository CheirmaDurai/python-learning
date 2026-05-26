import re

i = 1
while i <= 10:
    print(f"Current value of i: {i}")
    i += 1

pattern = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$"
while not re.match(pattern, input("Enter the password: ")):
    print("Password is weak. It must be at least 8 characters long and include uppercase letters, lowercase letters, and digits.")

print("Password is strong.")

# option 1
numbers = input("Enter numbers to display in reverse order:")
reverse_numbers = ''
i = 0
while i < len(numbers):
    reverse_numbers += numbers[len(numbers) - 1 - i]
    i += 1
print(reverse_numbers)

# option 2
reverse_num = int(numbers[::-1])

print(reverse_num)