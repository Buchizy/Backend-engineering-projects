import sqlite3

conn = sqlite3.connect("database.db")

conn.execute("""
ALTER TABLE tasks ADD COLUMN created_at TEXT
""")

conn.close()

print("Column added!")
