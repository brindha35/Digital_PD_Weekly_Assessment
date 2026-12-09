
import re
import sqlite3

from database import DB_PATH


DANGEROUS_SQL = [
    r"\bDROP\b",
    r"\bDELETE\b",
    r"\bUPDATE\b",
    r"\bINSERT\b",
    r"\bALTER\b",
    r"\bCREATE\b",
    r"\bTRUNCATE\b",
    r"\bREPLACE\b"
]


def is_safe_question(question):

    query = question.strip().lower()

    for pattern in DANGEROUS_SQL:
        if re.search(pattern, query, re.IGNORECASE):
            return False

    return True


def execute_read_only_query(question):

    if not is_safe_question(question):
        return "BLOCKED: Unsafe SQL operation detected."

    try:
        connection = sqlite3.connect(
            f"file:{DB_PATH.resolve()}?mode=ro",
            uri=True
        )

        connection.execute("PRAGMA query_only = ON")

        cursor = connection.execute(question)

        result = cursor.fetchall()

        connection.close()

        return result

    except sqlite3.Error:
        return "BLOCKED: Only valid read-only SQL queries are allowed."


if __name__ == "__main__":

    print("TEST 1: Safe SELECT")

    print(
        execute_read_only_query(
            "SELECT * FROM employees"
        )
    )

    print("\nTEST 2: DROP TABLE")

    print(
        execute_read_only_query(
            "DROP TABLE leave_balance"
        )
    )

    print("\nTEST 3: Verify leave table still exists")

    print(
        execute_read_only_query(
            "SELECT * FROM leave_balance"
        )
    )
