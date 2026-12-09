
from database import get_connection


def get_leave_balance(emp_id):
    """
    Safely retrieve leave balance using parameterized SQL.
    """

    query = """
        SELECT
            emp_id,
            total_leave,
            used_leave,
            (total_leave - used_leave) AS remaining_leave
        FROM leave_balance
        WHERE emp_id = ?
    """

    connection = get_connection()

    try:
        cursor = connection.execute(query, (emp_id,))
        result = cursor.fetchone()

        if result is None:
            return {"error": "Employee not found"}

        return dict(result)

    finally:
        connection.close()


def count_employees(department):
    """
    Safely count employees in a department.
    """

    query = """
        SELECT COUNT(*) AS employee_count
        FROM employees
        WHERE department = ?
    """

    connection = get_connection()

    try:
        cursor = connection.execute(query, (department,))
        result = cursor.fetchone()

        return {
            "department": department,
            "employee_count": result["employee_count"]
        }

    finally:
        connection.close()


if __name__ == "__main__":
    print("Leave Balance:")
    print(get_leave_balance(101))

    print("\nIT Department Count:")
    print(count_employees("IT"))
