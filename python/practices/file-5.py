import argparse

parser = argparse.ArgumentParser(description="A simple file reader")
parser.add_argument("filename", help="The name of the file to read")
args = parser.parse_args()

try:
    with open(args.filename, "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print(f"File '{args.filename}' not found.")
except Exception as e:
    print(f"An error occurred: {e}")