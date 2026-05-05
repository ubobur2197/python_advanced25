import sqlite3
from typing import List, Dict

class ORM:
    def __init__(self, db_name: str):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()

    def create_table(self, table_name: str, columns: List[Dict]):
        column_defs = []
        for column in columns:
            column_defs.append(f"{column['name']} {column['type']}")

        self.cursor.execute(f"CREATE TABLE IF NOT EXISTS {table_name} ({', '.join(column_defs)})")
        self.conn.commit()

    def insert_data(self, table_name: str, data: List[Dict]):
        placeholders = []
        for _ in data[0].keys():
            placeholders.append("?")
        placeholders = ', '.join(placeholders)

        for item in data:
            self.cursor.execute(f"INSERT INTO {table_name} VALUES ({placeholders})", list(item.values()))
        self.conn.commit()

    def select_data(self, table_name: str):
        self.cursor.execute(f"SELECT * FROM {table_name}")
        return self.cursor.fetchall()

    def update_data(self, table_name: str, data: Dict, condition: str):
        sets = []
        for key, value in data.items():
            sets.append(f"{key} = ?")
        sets = ', '.join(sets)

        self.cursor.execute(f"UPDATE {table_name} SET {sets} WHERE {condition}", list(data.values()))
        self.conn.commit()

    def delete_data(self, table_name: str, condition: str):
        self.cursor.execute(f"DELETE FROM {table_name} WHERE {condition}")
        self.conn.commit()

orm = ORM("example.db")
orm.create_table("users", [{"name": "id", "type": "INTEGER"}, {"name": "name", "type": "TEXT"}])
orm.insert_data("users", [{"id": 1, "name": "John"}, {"id": 2, "name": "Jane"}])
print(orm.select_data("users"))
orm.update_data("users", {"name": "Bob"}, "id = 1")
print(orm.select_data("users"))
orm.delete_data("users", "id = 2")
print(orm.select_data("users"))