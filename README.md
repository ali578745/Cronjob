# 🕒 Python Task Scheduler (SQLite)

A lightweight cron-like task scheduler built using **Python + SQLite**.  
It allows you to create tasks with execution times, automatically checks for due tasks, and marks them as completed.

---

DOWNLOAD DB BROWSER FOR SQL LITE

## 📂 Project Structure

```text
Cronjob/
├── database.py        # Creates the database and tasks table
├── add_task.py        # (Optional) Add tasks manually via Python
├── script.py          # Scheduler: checks & executes pending tasks
├── tasks.db           # SQLite database (ignored in Git)
├── .gitignore
└── README.md
```

> ⚠️ `tasks.db` is intentionally **not pushed to GitHub**.

---

## 🧱 Database Schema

Table: `tasks`

| Column         | Type     | Description                    |
| -------------- | -------- | ------------------------------ |
| id             | INTEGER  | Auto-increment primary key     |
| task_name      | TEXT     | Name of the task               |
| description    | TEXT     | Task description               |
| execution_time | DATETIME | When the task should run (UTC) |
| status         | TEXT     | `pending` → `completed`        |

Default status is **`pending`**.

---

## 🚀 How to Run the Project (Step-by-Step)

### 1️⃣ Create the database & table (run once)

```bash
python database.py
```

This will:

- Create `tasks.db`
- Create the `tasks` table (if it doesn’t exist)

---

### 2️⃣ Add tasks

#### Option A — Using DB Browser for SQLite

```sql
INSERT INTO tasks (task_name, description, execution_time, status)
VALUES (
    'Sample Task',
    'Prints current time',
    datetime('now', '+2 minutes'),
    'pending'
);
```

> `datetime('now')` uses **UTC time**.

---

#### Option B — Using Python (if you have `add_task.py`)

```bash
python add_task.py
```

---

### 3️⃣ Run the scheduler

```bash
python script.py
```

What it does:

- Runs every 60 seconds
- Checks for tasks where:
  - `status = 'pending'`
  - `execution_time <= current_time`
- Executes them
- Updates status → `completed`

---

## 🖥️ Example Scheduler Output

```text
2026-02-13 07:05:00 : Checking tasks...
2026-02-13 07:06:00 : Executing task ID=4 → status updated to COMPLETED
2026-02-13 07:07:00 : Checking tasks...
```

---

## ⏱️ Timezone Notes

- SQLite `datetime('now')` uses **UTC**
- Scheduler uses **UTC**
- Always store & compare times in UTC

---

## 🧪 Useful SQL Commands

View all tasks:

```sql
SELECT * FROM tasks;
```

Reset all tasks:

```sql
UPDATE tasks
SET execution_time = datetime('now', '+1 minute'),
    status = 'pending';
```

Delete completed tasks:

```sql
DELETE FROM tasks WHERE status = 'completed';
```

---

## 🔮 Future Improvements

- User input for task creation
- Task types (command / function / API call)
- Retry & failure handling
- Logging to file
- SQLAlchemy migration
- FastAPI integration

---
