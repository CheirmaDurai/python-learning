from pathlib import Path

file_path = Path("tasks.txt")

if not file_path.is_file():
    print("File does not exist")
    file = open("tasks.txt", "w")
    file.write("First line\n")
    file.write("Second line\n")
    file.close()

try:
    with open("tasks.txt", "a") as file:
        file.write("New line\n")

except Exception as e:
    print(f"An error occurred: {e}")


lines = []
try:
    with open("tasks.txt", "r") as file:
        lines = file.readlines()

except Exception as e:
    print(f"An error occurred: {e}")


print("File content:")
for line in lines:
    print(line.strip())


