
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database" / "employee.db"
SCHEMA_PATH = BASE_DIR / "database" / "schema.sql"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_database():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = get_connection()

    with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
        schema = file.read()

    connection.executescript(schema)

    # Sample employee records
    connection.execute("""
        INSERT OR IGNORE INTO employees
        (emp_id, emp_name, department, role, salary)
        VALUES (101, 'Arun', 'IT', 'employee', 45000)
    """)

    connection.execute("""
        INSERT OR IGNORE INTO employees
        (emp_id, emp_name, department, role, salary)
        VALUES (102, 'Priya', 'HR', 'hr', 55000)
    """)

    connection.execute("""
        INSERT OR IGNORE INTO employees
        (emp_id, emp_name, department, role, salary)
        VALUES (103, 'Kumar', 'IT', 'employee', 40000)
    """)

    # Sample leave balances
    connection.execute("""
        INSERT OR IGNORE INTO leave_balance
        (emp_id, total_leave, used_leave)
        VALUES (101, 20, 5)
    """)

    connection.execute("""
        INSERT OR IGNORE INTO leave_balance
        (emp_id, total_leave, used_leave)
        VALUES (102, 20, 3)
    """)

    connection.execute("""
        INSERT OR IGNORE INTO leave_balance
        (emp_id, total_leave, used_leave)
        VALUES (103, 20, 8)
    """)

    connection.commit()
    connection.close()

    print("Database initialized successfully!")


if __name__ == "__main__":
    initialize_database()
