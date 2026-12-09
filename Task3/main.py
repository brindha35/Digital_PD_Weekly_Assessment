
from database import initialize_database
from router import route_question


def run_task3():

    initialize_database()

    test_cases = [
        {
            "question": "What is the company leave policy?",
            "role": "employee"
        },
        {
            "question": "What is my leave balance?",
            "role": "employee"
        },
        {
            "question": "How many employees are in the IT department?",
            "role": "employee"
        },
        {
            "question": "What is the leave policy and my leave balance?",
            "role": "employee"
        },
        {
            "question": "What is the salary revision policy?",
            "role": "employee"
        },
        {
            "question": "What is the salary revision policy?",
            "role": "hr"
        }
    ]

    print("\n================================")
    print("ENTERPRISE DATA AND SECURITY")
    print("================================")

    for index, test in enumerate(test_cases, start=1):

        question = test["question"]
        role = test["role"]

        result = route_question(
            question,
            role=role,
            emp_id=101
        )

        print(f"\nQUESTION {index}")
        print("Role:", role)
        print("Question:", question)
        print("Chosen Route:", result["route"])

        if result["route"] == "BOTH":
            print("RAG Result:", result["policy_result"])
            print("SQL Result:", result["sql_result"])
        else:
            print("Answer:", result.get("answer"))

    print("\n================================")
    print("TASK 3 DEMONSTRATION COMPLETED")
    print("================================")


if __name__ == "__main__":
    run_task3()
