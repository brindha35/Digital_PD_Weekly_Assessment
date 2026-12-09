
from rag_engine import answer_policy_question
from sql_tools import get_leave_balance, count_employees


def route_question(question, role="employee", emp_id=101):
    q = question.lower()

    policy_keywords = [
        "policy", "leave rules", "working hours",
        "work from home", "salary revision", "increment",
        "sick leave", "casual leave"
    ]

    data_keywords = [
        "leave balance", "remaining leave",
        "how many employees", "employee count",
        "department count"
    ]

    is_policy = any(word in q for word in policy_keywords)
    is_data = any(word in q for word in data_keywords)

    if is_policy and is_data:
        route = "BOTH"

        policy_answer = answer_policy_question(question, role)

        sql_answer = get_leave_balance(emp_id)

        return {
            "route": route,
            "policy_result": policy_answer,
            "sql_result": sql_answer
        }

    elif is_policy:
        route = "RAG"

        return {
            "route": route,
            "answer": answer_policy_question(question, role)
        }

    elif is_data:
        route = "SQL"

        if "department" in q or "employees" in q:
            return {
                "route": route,
                "answer": count_employees("IT")
            }

        return {
            "route": route,
            "answer": get_leave_balance(emp_id)
        }

    return {
        "route": "UNKNOWN",
        "answer": "I don't know."
    }


if __name__ == "__main__":

    questions = [
        "What is the company leave policy?",
        "What are the working hours policy?",
        "What is my leave balance?",
        "How many employees are in the IT department?",
        "What is the leave policy and my leave balance?",
        "What is the salary revision policy?"
    ]

    for index, question in enumerate(questions, start=1):
        result = route_question(question, role="employee")

        print(f"\nQuestion {index}: {question}")
        print("Chosen Route:", result["route"])
        print("Result:", result.get("answer", result))
