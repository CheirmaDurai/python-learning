class Employee:
    def __init__(self, name, age, salary):
        self.name = name # Public attribute
        self._age = age # Protected attribute
        self.__salary = salary  # Private attribute
    
    @property
    def salary(self):
        return self.__salary
    
    @salary.setter
    def salary(self, value):
        if value < 0:
            print(f"Salary cannot be negative value {value}. Salary not updated.")
        else:
            self.__salary = value
    
    def overwrite_salary(self, value):
        # self.__salary = value # This will change the salary without validation (not recommended)
        self.salary = value

    def display_info(self):
        print(f"Name: {self.name}, Age: {self._age}, Salary: {self.__salary}")

e1 = Employee("John", 30, 50000)
e1.display_info()
e1.name = "Doe"  # Modifying public attribute
e1._age = 35  # Modifying protected attribute (not recommended)
e1.__salary = 60000  # This will not change the salary due to name mangling
e1.display_info()
e1._Employee__salary = 60000  # This will change the salary (not recommended)
e1.display_info()

print(f"Salary: {e1.salary}")  # Accessing salary using getter
e1.salary = -10000  # Attempting to set a negative salary
e1.salary = 70000  # Setting a valid salary
e1.display_info()

e1.overwrite_salary(-1)
e1.display_info()