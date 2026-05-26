text = "Python programmer"
print(f"First six characters: {text[0:6]}")
length = len(text)
print(f"Option 1 - Last six characters: {text[-6:]}") # By default the end index is the length of the string
print(f"Option 1 alias - Last six characters: {text[-6:length]}")
print(f"Option 2 - Last six characters: {text[length-6:length]}")
print(f"Every second character: {text[::2]}")

print(f"Reversed string: {text[::-1]}")