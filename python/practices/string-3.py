import re

text = " i love python programming "
print(f"String without whitespace: {text.strip()}")
print(f"Title case: {text.strip().title()}")
# count how many times 'o' appears in the string
print(f"Count of 'o': {text.count('o')}")

text2 = "123abc"
print(f"Option 1 - Is text2 alphanumeric? {text2.isalnum()}")
print(f"Option 2 - Is text2 alphanumeric using regular expressions? {re.match('^[a-zA-Z0-9]+$', text2) is not None}")