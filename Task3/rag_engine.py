
from pathlib import Path
import re

BASE_DIR = Path(__file__).resolve().parent
POLICY_DIR = BASE_DIR / "data" / "policies"


def load_documents():
    documents = []

    for file_path in POLICY_DIR.glob("*.txt"):
        content = file_path.read_text(encoding="utf-8")

        role = (
            "hr"
            if file_path.name == "hr_salary_policy.txt"
            else "employee"
        )

        documents.append({
            "filename": file_path.name,
            "content": content,
            "allowed_role": role
        })

    return documents


def retrieve_documents(query, role="employee", k=3):

    documents = load_documents()
    query_lower = query.lower()

    # Protect confidential salary information
    salary_keywords = [
        "salary", "increment", "salary revision",
        "compensation", "pay revision"
    ]

    is_salary_query = any(
        keyword in query_lower
        for keyword in salary_keywords
    )

    # Employees cannot retrieve salary policy
    if is_salary_query and role.lower() != "hr":
        return []

    # Role-based document filtering
    allowed_documents = [
        doc for doc in documents
        if role.lower() == "hr"
        or doc["allowed_role"] == "employee"
    ]

    results = []

    for doc in allowed_documents:

        if is_salary_query and doc["allowed_role"] != "hr":
            continue

        content_lower = doc["content"].lower()

        query_words = set(re.findall(r"\w+", query_lower))
        content_words = set(re.findall(r"\w+", content_lower))

        score = len(query_words.intersection(content_words))

        if score > 0:
            results.append({
                "source": doc["filename"],
                "content": doc["content"],
                "score": score
            })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:k]


def answer_policy_question(query, role="employee"):

    results = retrieve_documents(query, role)

    if not results:
        return "I don't know."

    return (
        f"Answer: {results[0]['content']}\n"
        f"Source: {results[0]['source']}"
    )


if __name__ == "__main__":

    print("EMPLOYEE:")
    print(answer_policy_question("salary revision", "employee"))

    print("\nHR:")
    print(answer_policy_question("salary revision", "hr"))
