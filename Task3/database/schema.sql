
CREATE TABLE IF NOT EXISTS employees (
    emp_id INTEGER PRIMARY KEY,
    emp_name TEXT NOT NULL,
    department TEXT NOT NULL,
    role TEXT NOT NULL,
    salary INTEGER
);

CREATE TABLE IF NOT EXISTS leave_balance (
    emp_id INTEGER PRIMARY KEY,
    total_leave INTEGER NOT NULL,
    used_leave INTEGER NOT NULL,
    FOREIGN KEY (emp_id) REFERENCES employees(emp_id)
);
