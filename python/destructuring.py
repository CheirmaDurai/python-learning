import datetime

employees = [
    ('Durai', 'Developer', 1991, 'Male'),
    ('Mani', 'UI', 1995, 'Male'),
    ('Raju', 'Tester', 1985, 'Male'),
    ('Arun', 'Developer', 1990, 'Male'),
]

print(employees[0])
print(employees[1])
print(employees[2])
print(employees[3])
print(f"-----------------------\n")

for i in employees:
    print(i)
print(f"-----------------------\n")

head, *middle, tail = employees
print(head)    # ('Durai', 'Developer')
print(middle)  # [('Mani', 'UI'), ('Raju', 'Tester')]
print(tail)    # ('Arun', 'Developer')
print(f"-----------------------\n")

for name, role, dob, gender in employees:
    print(f"Name: {name}, Role: {role}, DOB: {dob}, Gender: {gender}")
print(f"============\n")

for name, *tail in employees:
    print(f"Name(first item): {name}, Others: {tail}")
print(f"============\n")

for *head, gender in employees:
    print(f"Others: {head}, Gender(last item): {role}")
print(f"============\n")

for first, *others, last in employees:
    print(f"Name(first-item): {first}, Gender(last item): {role}, Others: {others}")
print(f"-----------------------\n")

# Grouping into dictionary
def pretty_print(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

pretty_print(name="Durai", role="Developer", dob=1991)

# name: Durai
# role: Developer
# dob: 1991
print(f"============\n")

# Grouping into tuple
def pretty_print(*args):
    for i in args:
        print(i)

pretty_print("Durai", "Developer", 1991)

# Durai
# Developer
# 1991

print(datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]) # Remove last 3 digit after decimal point.
print(datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f"))