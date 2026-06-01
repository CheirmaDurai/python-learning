from pathlib import Path
import os
import shutil

Path("parent/child").mkdir(parents=True, exist_ok=True)

list_of_files = os.listdir()
print("Files in the current directory:")
for file in list_of_files:
    if Path(file).is_file():
        print(f"File: {file}")
    else:
        print(f"Directory: {file}")

source_file = Path("parent/child/file.txt").touch(exist_ok=True)
destination = Path("destination")
destination.mkdir(exist_ok=True)

try:
    shutil.copy("parent/child/file.txt", "destination/file.txt")
    print(f"File copied to destination")

    shutil.move("destination/file.txt", "destination/moved_file.txt")
    print(f"File moved to destination")

    os.remove("destination/moved_file.txt")
    print(f"File removed from destination")
    # shutil.rmtree("destination")
except Exception as e:
    print(f"An error occurred: {e}")