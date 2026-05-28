student = {"name": "John", "age": 20, "grade": "A"}
print(f"Student Name: {student['name']}")

print("\nStudent Information:")
for key, value in student.items():
    print(f"{key.capitalize()}: {value}")

student["grade"] = "A+"
student["city"] = "Delhi"

print("\nUpdated Student Information:")
for key, value in student.items():
    print(f"{key.capitalize()}: {value}")

friends = {
    "Durai": 8608562869,
    "Raju": 9524343657,
    "Suresh": 9876543210
}

print("\nFriends and their phone numbers:")
for name, number in friends.items():
    print(f"{name}: {number}")

keys = friends.keys()
print("\nFriend Names:")
for name in keys:
    print(name)

values = friends.values()
print("\nFriend Phone Numbers:")
for number in values:
    print(number)