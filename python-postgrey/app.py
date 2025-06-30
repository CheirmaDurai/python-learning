import sys
from database import Database
from empoyee import Employee
from skill import Skill
from employee_skill import EmployeeSkill

database = Database()
database.create_tables()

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
        employee.add_employee()
    elif user_input == '2':
        employee.view_employees()
    elif user_input == '3':
        employee.update_employee()
    elif user_input == '4':
        employee.delete_employee()
    elif user_input == '5':
        skill.add_skill()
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

database.commit()
print("Done")