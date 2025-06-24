from operator import itemgetter

def search(students, expected, finder):
    for student in students:
        if finder(student) == expected:
            return student
        else:
            continue
    raise RuntimeError(f'Can\'t find the expected student {expected}')

students = [
    {
        'name': 'Ram', 'age': 15, 'marks': 400
    },
    {
        'name': 'Raj', 'age': 17, 'marks': 300
    },
    {
        'name': 'Mani', 'age': 14, 'marks': 250
    },
    {
        'student_name': 'Ravin', 'age': 14
    }
]

def get_student(student):
    return student['name'] if 'name' in student  else None

student = search(students, 'Raj', get_student)
print(student)

try:
    student = search(students, 'Ravin', get_student)
    print(student)
except Exception as e:
    print(f'ERROR:\' {e}')

try:
    #python in-built function in operator module
    student = search(students, 'Ravin', itemgetter('name'))
    print(student)
except Exception as e:
    print(f'ERROR:\' {e}')

#lamda function
student = search(students, 'Ravin', lambda x: x['name'] if 'name' in x else None)
print(student)
