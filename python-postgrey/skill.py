from database import Database
import datetime

class Skill():
    def __init__(self, database: Database):
        self.db = database

    def create(self, name: str):
        data = {
            'name': name,
            'created_at': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
        }
        return self.db.insert('skills', data)

    def add_skill(self):
        name = input("Skill name:")
        return self.create(name)

    def get_skills(self):
        query = "SELECT * FROM skills;"
        return self.db.fetch_all(query)
    
    def view_skills(self):
        data = self.get_skills()
        print("Skill Id\tSkill Name\t\t\t\tCreated Datetime")
        for i in data:
            print(f"{i['id']}\t\t{i['name']}\t\t\t\t{i['created_at']}")
    
    def delete_skill(self):
        name = input("Skill name:")
        query = 'DELETE FROM skills WHERE name = %(name)s'
        affected_rows = self.db.delete(query, {'name': name})
        return affected_rows
