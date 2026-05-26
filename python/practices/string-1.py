name = input("Enter your name: ")
print(f"First character: {name[0]}")
print(f"Last character: {name[-1]}")
print(f"Length of the name: {len(name)}")

str1 = "Hello"
str2 = "World"
concatenated = str1 + " " + str2
print(f"Option1: Concatenated string: {str1} {str2}")
print(f"Option2: Concatenated string: {concatenated}")
print(str1, str2)
print(str1, str2, sep = "-")