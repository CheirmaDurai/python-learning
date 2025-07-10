from database import Database
import datetime

class Skill():
    def __init__(self, database: Database):
        self.db = database

    def create(self, category: str, name: str):
        data = {
            'skill_category': category,
            'name': name,
            'created_at': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
        }
        return self.db.insert('skills', data)

    def add_skill(self):
        query = "SELECT enumlabel as skill_category FROM pg_enum JOIN pg_type ON pg_enum.enumtypid = pg_type.oid WHERE pg_type.typname = 'skill_categories';"
        skill_categories = self.db.fetch_all(query)
        category = input(f"Category name({' / '.join([i['skill_category'] for i in skill_categories])}):")
        name = input("Skill name:")
        return self.create(category, name)

    def get_skills(self):
        query = "SELECT * FROM skills ORDER BY id;"
        return self.db.fetch_all(query)
    
    def get_top_skills(self):
        query = """
            select distinct on(s.skill_category) skill_category, s."name", count(es.skill_id) as skill_count
            from skills s
            join employee_skills es on es.skill_id  = s.id 
            group by s.skill_category, s."name"
            order by s.skill_category, skill_count desc;
        """
        return self.db.fetch_all(query)
    
    def view_skills(self):
        data = self.get_skills()
        print("Skill Id\tCategory Name\tSkill Name\t\t\t\tCreated Datetime")
        for i in data:
            print(f"{i['id']}\t\t{i['skill_category']}\t\t{i['name']}\t\t\t\t{i['created_at']}")
        
        print("\n\n=======================Category-wise Top Skills=====================")
        data = self.get_top_skills()
        print("Category Name\tSkill Name\tEmployee Count")
        for i in data:
            print(f"{i['skill_category']}\t\t{i['name']}\t\t{i['skill_count']}")
    
    def delete_skill(self):
        name = input("Skill name:")
        query = 'DELETE FROM skills WHERE name = %(name)s'
        affected_rows = self.db.delete(query, {'name': name})
        return affected_rows
