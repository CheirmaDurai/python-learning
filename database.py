import sqlite3

class Database():
    def __init__(self):
        self.conn = None

    def connect_sqlite(self):
        self.conn = sqlite3.connect("test.db")

    def create_tables(self):
        with self.conn:
            self.conn.execute('''
                            CREATE TABLE IF NOT EXISTS "books" (
                                "title"	TEXT,
                                "author"	TEXT,
                                "published_date"	TEXT,
                                "book_id"	INTEGER NOT NULL,
                                PRIMARY KEY("book_id" AUTOINCREMENT)
                            );
                            ''')
            
            self.conn.execute('''
                            CREATE TABLE IF NOT EXISTS "book_reviewers" (
                                "person_name"	TEXT,
                                "location"	TEXT,
                                "review_count"	INTEGER,
                                "person_id"	INTEGER NOT NULL,
                                PRIMARY KEY("person_id" AUTOINCREMENT)
                            );
                            ''')
            
            self.conn.execute('''
                            CREATE TABLE IF NOT EXISTS "temparature_readings" (
                                "temparature_id"	INTEGER NOT NULL,
                                "temparature"	TEXT,
                                "date"	TEXT,
                                "time"	TEXT,
                                PRIMARY KEY("temparature_id" AUTOINCREMENT)
                            );
                            ''')
            
            self.conn.execute('''
                            CREATE TABLE IF NOT EXISTS "empoyees" (
                                "employee_id" INTEGER NOT NULL,
                                "employee_name" TEXT,
                                "salary" TEXT,
                                PRIMARY KEY("employee_id" AUTOINCREMENT)
                            );
                            ''')

    def create_entry(self):
        pass

    def get_entries(self):
        pass