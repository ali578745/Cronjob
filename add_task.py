import sqlite3
conn =sqlite3.connect('tasks.db')

cursor = conn.cursor()

cursor.execute('''
               INSERT INTO tasks(task_name,description,execution_time)
               VALUES(?,?,?)
               '''
               ,(   
                   'Task 5',
                   'Prints Current Time',
                   '2026-02-12 06:00:00',
               )
)

conn.commit()
conn.close()

# EXECUTE SQL DB BROWSER QUERY
# INSERT INTO tasks (task_name, description, execution_time, status)
# VALUES (
#     'Task 5',
#     'Prints current time',
#     datetime('now', '+2 minutes'),
#     'PENDING'
# );
