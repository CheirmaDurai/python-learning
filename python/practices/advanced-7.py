while (data := input("Enter some data (or 'exit' to quit): ")) != 'exit':
    print(f"You entered: {data}")

names = ["python", "rocks", "ai", "programming"]

names_lengths = [length for name in names if (length := len(name)) > 4]
print(f"Names: {names}")
print(f"Lengths of names longer than 4 characters: {names_lengths}")