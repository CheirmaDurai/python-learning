from database import Database

class Employee():
    def __init__(self, database: Database):
        self.db = database

    def create(self, name: str, email_id: str, department:str, salary):
        data = {
            'employee_name': name,
            'email_id': email_id,
            'department': department,
            'salary': salary
        }
        return self.db.insert('employees', data)

    def get_employee_departments(self):
        query = "SELECT enumlabel as department FROM pg_enum JOIN pg_type ON pg_enum.enumtypid = pg_type.oid WHERE pg_type.typname = 'emp_departments';"
        return self.db.fetch_all(query)
    
    def add_employee(self):
        departments = self.get_employee_departments()
        name = input("Employee name:")
        email_id = input("Employee Email address:")
        department = input(f"Department name({' / '.join([i['department'] for i in departments])}):")
        salary = input("Employee salary:")
        return self.create(name, email_id, department, salary)

    def get_employees(self):
        query = """
            SELECT e.*, RANK() OVER(ORDER BY e.salary DESC) as salary_rank, RANK() OVER(partition by e.department ORDER BY e.salary DESC) as dept_salary_rank
            FROM employees e;
        """
        return self.db.fetch_all(query)
    
    def view_employees(self):
        data = self.get_employees()
        print("Employee Id\tEmployee Name\t\tEmail Address\t\tDepartment\tSalary\t\tSalary Rank\t\tDept. Salary Rank")
        for i in data:
            print(f"{i['employee_id']}\t\t{i['employee_name']}\t\t\t{i['email_id']}\t\t{i['department']}\t\t{i['salary']}\t\t{i['salary_rank']}\t\t\t{i['dept_salary_rank']}")
    
    def update(self, name: str, email_id: str, salary):
        data = {
            'employee_name': name,
            'email_id': email_id,
            'salary': salary
        }
        #return self.db.upsert('employees', data, ['email_id'])
        return self.db.update('employees', data, ['email_id'])
    
    def update_employee(self):
        email_id = input("Employee Email Address:")
        name = input("\nEmployee name:")
        salary = input("Employee Salary:")
        affected_rows = self.update(name, email_id, salary)
        return affected_rows
    
    def delete_employee(self):
        email_id = input("Employee Email Address:")
        query = 'DELETE FROM employees WHERE email_id = %(email_id)s'
        affected_rows = self.db.delete(query, {'email_id': email_id})
        return affected_rows
