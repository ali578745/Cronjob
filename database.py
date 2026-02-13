import sqlite3
conn =sqlite3.connect('tasks.db')

cursor = conn.cursor()

cursor.execute('''
              CREATE TABLE IF NOT EXISTS tasks(
                  id INTEGER PRIMARY KEY AUTOINCREMENT,
                  task_name TEXT NOT NULL,
                  description TEXT,
                  execution_time DATETIME NOT NULL,
                  status TEXT NOT NULL DEFAULT 'PENDING'
               ''') 

conn.commit()
conn.close() 