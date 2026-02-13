import time
import sqlite3
from datetime import datetime, timezone

while True:
    current_time = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')
    print(f"{current_time} : Checking tasks...")
    
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()


    cursor.execute('''
                SELECT id
                FROM tasks WHERE status = 'PENDING' AND execution_time <= ?
                
                ''',(current_time,))

    pending_tasks = cursor.fetchall()
    
    for (task_id,) in pending_tasks:
        cursor.execute('''
                    UPDATE tasks SET status = 'COMPLETED' WHERE id = ?
                    ''',(task_id,))
        print(f'{current_time} Executing Task : {task_id} -> Status Updated')
        
    conn.commit()
    conn.close()
    time.sleep(60)    