from retriever import get_filtered_docs
from llm import generate_answer

def run():
    role = input("Enter role: ")
    user_id = input("Enter user ID (if employee): ")
    query = input("Enter query: ")

    docs = get_filtered_docs(query, role, user_id)

    if not docs:
        print("Access Denied or No Data Found")
        return

    answer = generate_answer(query, docs)

    print("\n✅ Answer:\n", answer)

if __name__ == "__main__":
    run()