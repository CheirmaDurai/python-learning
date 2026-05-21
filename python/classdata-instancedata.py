class Student:
    school_name = "ABC High School"  # Class variable shared by all instances

    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}, School: {self.school_name}")


student1 = Student("Alice", 16)
student2 = Student("Bob", 17)

student1.display_info()
student2.display_info()

Student.school_name = "XYZ High School"
student1.display_info()
student2.display_info()