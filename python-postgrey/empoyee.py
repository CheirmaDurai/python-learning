from database import Database
from models.employee import Employee as EmployeeModel

class Employee():
    def __init__(self, database: Database):
        self.db = database

    def get_employee_departments(self):
        query = "SELECT enumlabel as department FROM pg_enum JOIN pg_type ON pg_enum.enumtypid = pg_type.oid WHERE pg_type.typname = 'emp_departments';"
        return self.db.fetch_all(query)
    
    def add_employee(self):
        departments = self.get_employee_departments()
        name = input("Employee name:")
        email_id = input("Employee Email address:")
        department = input(f"Department name({' / '.join([i['department'] for i in departments])}):")
        salary = input("Employee salary:")
        return EmployeeModel(database=self.db, name=name, email_id=email_id, salary=salary, department=department).save()

    def view_employees(self):
        data = EmployeeModel(database=self.db).get_all()
        print("Employee Id\tEmployee Name\t\tEmail Address\t\tDepartment\tSalary\t\tSalary Rank\t\tDept. Salary Rank")
        for i in data:
            print(f"{i['employee_id']}\t\t{i['employee_name']}\t\t\t{i['email_id']}\t\t{i['department']}\t\t{i['salary']}\t\t{i['salary_rank']}\t\t\t{i['dept_salary_rank']}")
    
    def update_employee(self):
        email_id = input("Employee Email Address:")
        name = input("\nEmployee name:")
        salary = input("Employee Salary:")
        return EmployeeModel(database=self.db, name=name, email_id=email_id, salary=salary).update()
    
    def delete_employee(self):
        email_id = input("Employee Email Address:")
        return EmployeeModel(self.db, email_id=email_id).delete()
