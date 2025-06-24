from database import Database

database = Database()
database.connect_sqlite()
database.create_tables()