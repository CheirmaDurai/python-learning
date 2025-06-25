import sqlite3

class Database():
    def __init__(self):
        self.connect_sqlite()
        self.set_cursor()
        

    def connect_sqlite(self):
        self.conn = sqlite3.connect("test.db")
        self.conn.row_factory = sqlite3.Row
        # Log all SQL statements
        self.conn.set_trace_callback(print)
    
    def set_cursor(self):
        self.cursor = self.conn.cursor()
    
    def execute(self, query, data):
        self.cursor.execute(query, data)
    
    def close_conn(self):
        self.conn.close()
    
    def commit(self):
        self.conn.commit()

    def __del__(self):
        self.close_conn()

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
                            CREATE TABLE IF NOT EXISTS "employees" (
                                "employee_id" INTEGER NOT NULL,
                                "employee_name" TEXT,
                                "email_id" TEXT DEFAULT NULL UNIQUE,
                                "salary" TEXT,
                                PRIMARY KEY("employee_id" AUTOINCREMENT)
                            );
                            ''')

    def insert(self, table_name: str, data: dict):
        columns = list(data.keys())
        column_names = ', '.join(columns)
        named_params = ', '.join(f":{i}" for i in columns)
        query = f"INSERT INTO {table_name} ({column_names}) VALUES ({named_params});"
        self.execute(query, data)
        self.commit()
        inserted_id = self.cursor.lastrowid
        return inserted_id

    def fetch_all(self, query: str, params: dict = None):
        params = params or {}
        self.execute(query, params)
        return self.cursor.fetchall()
