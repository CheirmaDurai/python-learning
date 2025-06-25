import sys
from database import Database
from empoyee import Employee

database = Database()
database.create_tables()

employee = Employee(database)
menu = "1. Add new entry\n2. Get Entries \n3. Update an entry\n4. Delete an entry\n5. Exit\n \nEnter your choice:"
while(user_input := input(menu)) != '5':
    if user_input == "1":
        employee.add_employee()
    elif user_input == '2':
        employee.view_employees()
    elif user_input == '3':
        employee.update_employee()
    elif user_input == '4':
        employee.delete_employee()
    else:
        print('Invalid option provided, please try again')

database.commit()
print("Done")