import re

text = input("Enter a string: ")
result = re.findall(r'[aeiou]', text, re.IGNORECASE)
print(len(result))

vowels = ['a', 'e', 'i', 'o', 'u']
count = 0
for char in text:
    if char.lower() in vowels:
        count += 1
print(f"Number of vowels in the string: {count}")


# Palindrome check
if text.lower() == text[::-1].lower():
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")