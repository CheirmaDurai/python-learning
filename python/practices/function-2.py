def full_name(first_name, last_name):
    return first_name + " " + last_name

def area_of_rectangle(length, width = 10):
    return length * width

first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
print(f"Full name: {full_name(first_name, last_name)}")

length = 20
print(f"Area of rectangle with length {length} and default width: {area_of_rectangle(length)}")
print(f"Area of rectangle with length {length} and width 15: {area_of_rectangle(length, 15)}")
