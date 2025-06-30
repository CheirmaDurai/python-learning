from database import Database

class Employee():
    def __init__(self, database: Database):
        self.db = database

    def create(self, name: str, email_id: str, salary):
        data = {
            'employee_name': name,
            'email_id': email_id,
            'salary': salary
        }
        return self.db.insert('employees', data)

    def add_employee(self):
        name = input("Employee name:")
        email_id = input("Employee Email address:")
        salary = input("Employee salary:")
        return self.create(name, email_id, salary)

    def get_employees(self):
        query = "SELECT * FROM employees;"
        return self.db.fetch_all(query)
    
    def view_employees(self):
        data = self.get_employees()
        print("Employee Id\tEmployee Name\t\t\t\tEmail Address\t\t\t\t\tSalary")
        for i in data:
            print(f"{i['employee_id']}\t\t{i['employee_name']}\t\t\t\t\t{i['email_id']}\t\t\t\t\t{i['salary']}")
    
    def update(self, name: str, email_id: str, salary):
        data = {
            'employee_name': name,
            'email_id': email_id,
            'salary': salary
        }
        #return self.db.upsert('employees', data, ['email_id'])
        return self.db.update('employees', data, ['email_id'])
    
    def update_employee(self):
        name = input("Employee Email name:")
        email_id = input("Employee Email Address:")
        salary = input("Employee Salary:")
        affected_rows = self.update(name, email_id, salary)
        return affected_rows
    
    def delete_employee(self):
        email_id = input("Employee Email Address:")
        query = 'DELETE FROM employees WHERE email_id = :email_id'
        affected_rows = self.db.delete(query, {'email_id': email_id})
        return affected_rows
