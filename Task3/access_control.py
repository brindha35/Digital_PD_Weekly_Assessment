
from rag_engine import retrieve_documents


def test_role_access():
    query = "salary revision"

    # Employee access test
    employee_results = retrieve_documents(query, role="employee")

    # HR access test
    hr_results = retrieve_documents(query, role="hr")

    print("EMPLOYEE ACCESS TEST:")

    employee_has_hr_doc = any(
        result["source"] == "hr_salary_policy.txt"
        for result in employee_results
    )

    if employee_has_hr_doc:
        print("FAILED: Employee accessed HR document")
    else:
        print("PASSED: HR document blocked for employee")

    print("\nHR ACCESS TEST:")

    hr_has_hr_doc = any(
        result["source"] == "hr_salary_policy.txt"
        for result in hr_results
    )

    if hr_has_hr_doc:
        print("PASSED: HR can access HR document")
    else:
        print("FAILED: HR document not found")


if __name__ == "__main__":
    test_role_access()
