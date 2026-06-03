import sqlite3
conn = sqlite3.connect('item.db')
tables = [row[0] for row in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")]
print("📦 Таблицы:", tables)
conn.close()