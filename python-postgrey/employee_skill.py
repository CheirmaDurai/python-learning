from database import Database
import datetime

class EmployeeSkill():
    def __init__(self, database: Database):
        self.db = database

    def create(self, skill_id: int, employee_id: int, used_at: str):
        data = {
            'employee_id': employee_id,
            'skill_id': skill_id,
            'used_at': datetime.datetime.strptime(used_at, "%d-%m-%Y %H:%M:%S").strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
        }
        return self.db.insert('employee_skills', data)

    def add_employee_skill(self):
        employee_id = input("Employee Id:")
        skill_id = input("Skill Id:")
        used_at = input("Used datetime(dd-mm-yyyy H:M:S):")
        return self.create(employee_id=employee_id, skill_id=skill_id, used_at=used_at)

    def get_employee_skills(self, employee_id=None):
        query = """SELECT e.employee_name, s.name as skill_name, es.used_at FROM employee_skills as es
                JOIN employees as e ON e.employee_id = es.employee_id
                JOIN skills as s ON s.id = es.skill_id
        """
        if employee_id:
            query += " WHERE es.employee_id = %(employee_id)s"
        
        return self.db.fetch_all(query, {'employee_id': employee_id})
    
    def view_employee_skills(self, all=False):
        if not all:
            employee_id = input("Enter employee Id:")
            data = self.get_employee_skills(employee_id)
            print("-----------Employee Skills-------------")
        else:
            data = self.get_employee_skills()
            print("-----------All Employee Skills-------------")
        
        print("Employee Name\t\tSkill\t\tUsed Datetime")
        for i in data:
            print(f"{i['employee_name']}\t\t\t{i['skill_name']}\t\t{i['used_at']}")
    
    def delete_employee_skill(self):
        employee_id = input("Employee Id:")
        skill_id = input("Skill Id:")
        query = 'DELETE FROM employee_skills WHERE employee_id = %(employee_id)s AND skill_id = %(skill_id)s'
        affected_rows = self.db.delete(query, {'employee_id': employee_id, 'skill_id': skill_id})
        return affected_rows
