from database import Database

class Employee:
    def __init__(self, database: Database, email_id: str = '', name: str = '', salary: int = 0, department: str = 'Others', s_rank: int = 0, d_rank: int = 0):
        self.db = database
        self.name = name
        self.email_id = email_id
        self.salary = salary
        self.department = department
        self.salary_rank = s_rank
        self.department_rank = d_rank

    def __repr__(self):
        # Object initialization with arguments as string format
        return f"Employee(database={Database}, email_id={self.email_id}, name={self.name}, salary={self.salary}, department={self.department}, s_rank={self.salary_rank}, d_rank={self.department_rank})"
    
    def get_all(self):
        query = """
            SELECT e.*, RANK() OVER(ORDER BY e.salary DESC) as salary_rank, RANK() OVER(partition by e.department ORDER BY e.salary DESC) as dept_salary_rank
            FROM employees e;
        """
        return self.db.fetch_all(query)
    
    def save(self):
        data = {
            'employee_name': self.name,
            'email_id': self.email_id,
            'department': self.department,
            'salary': self.salary
        }

        return self.db.insert('employees', data)
    
    def update(self) -> int:
        data = {
            'employee_name': self.name,
            'email_id': self.email_id,
            'salary': self.salary
        }
        return self.db.update('employees', data, ['email_id'])
    
    def delete(self) -> int:
        query = 'DELETE FROM employees WHERE email_id = %(email_id)s'
        return self.db.delete(query, {'email_id': self.email_id})
