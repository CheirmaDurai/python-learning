file = open("notes.txt", "w")
file.write("Learning Python is fun!")
file.close()

print("============================Read File============================")
file = open("notes.txt", "r")
content = file.read()
print(content)
file.close()