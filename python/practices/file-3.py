import os
from pathlib import Path

print(f"Current working directory: {os.getcwd()}")

list_of_files = os.listdir()
print("Files in the current directory:")
for file in list_of_files:
    if Path(file).is_file():
        print(f"File: {file}")
    else:
        print(f"Directory: {file}")