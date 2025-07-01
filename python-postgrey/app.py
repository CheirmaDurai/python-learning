import logging
from dotenv import load_dotenv
load_dotenv()

from database import Database
from empoyee import Employee
from skill import Skill
from employee_skill import EmployeeSkill

logging.basicConfig(
    filename="app.log",
    level=logging.DEBUG,  # Change to INFO, WARNING, ERROR, or CRITICAL as needed
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger('python-postgrey')

database = Database(logger)
database.create_tables()
database.commit()

employee = Employee(database)
skill = Skill(database)
employee_skill = EmployeeSkill(database)
menu = """---- Menu ------------
1. Add employee
2. Get employees
3. Update an employee
4. Delete an employee
5. Add Skill
6. Get skills
7. Delete skill
8. Add employee skill
9. Get All employee skill
10. Get Employee skill
11. Delete Employee skill
12. Exit

Enter your choice:"""
while(user_input := input(menu)) != '12':
    if user_input == "1":
        row = employee.add_employee()
        print(f"Created employee: {row}")
    elif user_input == '2':
        employee.view_employees()
    elif user_input == '3':
        affected_rows = employee.update_employee()
        print(f"Number of rows updated: {affected_rows}")
    elif user_input == '4':
        affected_rows = employee.delete_employee()
        print(f"Number of rows deleted: {affected_rows}")
    elif user_input == '5':
        row = skill.add_skill()
        print(f"Created skill: {row}")
    elif user_input == '6':
        skill.view_skills()
    elif user_input == '7':
        skill.delete_skill()
    elif user_input == '8':
        employee_skill.add_employee_skill()
    elif user_input == '9':
        employee_skill.view_employee_skills('all')
    elif user_input == '10':
        employee_skill.view_employee_skills()
    elif user_input == '11':
        employee_skill.delete_employee_skill()
    else:
        print('Invalid option provided, please try again')

print("Done")