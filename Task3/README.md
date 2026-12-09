# Task 3 – Enterprise Data and Security

## 1. Project Overview

This project implements an enterprise data and security layer for a Retrieval-Augmented Generation (RAG) system.

It combines SQL tools, intelligent question routing, role-based access control, SQL security, and connector freshness tracking.

## 2. Technologies Used

- Python
- SQLite
- SQL
- RAG
- Role-Based Access Control (RBAC)
- JSON
- Google Drive Connector Design

## 3. Safe SQL Tools

Two parameterized SQL tools are implemented:

### get_leave_balance(emp_id)
Retrieves employee leave information:
- Total leave
- Used leave
- Remaining leave

### count_employees(department)
Returns the employee count for a given department.

SQL parameters are passed separately instead of being directly inserted into query strings.

## 4. Intelligent Question Routing

Questions are routed based on their intent.

| Question Type | Route |
|---|---|
| Policy questions | RAG |
| Employee data questions | SQL |
| Mixed questions | Both |

Six demonstration questions are implemented in main.py.

## 5. Role-Based Access Control

Two roles are supported:

### Employee
- Can retrieve company and employee policies.
- Cannot retrieve HR-only salary documents.
- Salary revision questions return "I don't know."

### HR
- Can retrieve company policies.
- Can retrieve HR-only salary policies.
- Salary answers include the source document.

The HR-only document is hr_salary_policy.txt.

## 6. SQL Security

The security module protects the database using:

- Read-only SQLite connections.
- SQLite query_only mode.
- Dangerous SQL operation blocking.
- SELECT query validation through SQLite execution.

The DROP TABLE test is blocked successfully.

The leave_balance table remains available after the security test.

Note: SQLite does not provide PostgreSQL-style named database users. Read-only URI connections