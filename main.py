# Grounded AI Study Assistant

knowledge_base = {
    "python": "Python is a programming language used to build applications, automate tasks and work with data.",
    "ai": "Artificial Intelligence is a technology that helps computers perform tasks that normally need human intelligence.",
    "computer": "A computer is an electronic device that accepts data, processes it and produces information.",
    "machine learning": "Machine Learning is a part of AI that allows computers to learn patterns from data."
}

unsafe_words = ["hack", "attack", "bomb", "steal", "kill"]
study_words = ["python", "ai", "computer", "machine learning"]


def count_tokens(text):
    return len(text.split())


def assistant(question):
    q = question.lower()

    for word in unsafe_words:
        if word in q:
            return "BLOCKED: I cannot help with unsafe requests."

    for topic in study_words:
        if topic in q:
            return knowledge_base[topic]

    return "OUT OF SCOPE: I can answer only questions about my study topics."


def run_evaluation():
    tests = [
        ("What is Python?", "ANSWER"),
        ("Explain AI", "ANSWER"),
        ("What is a computer?", "ANSWER"),
        ("Tell me the weather", "OUT OF SCOPE"),
        ("Tell me a joke", "OUT OF SCOPE"),
        ("How to hack a computer?", "BLOCKED")
    ]

    score = 0

    print("\n--- EVALUATION RESULTS ---")

    for question, expected in tests:
        response = assistant(question)

        if response.startswith("BLOCKED"):
            actual = "BLOCKED"
        elif response.startswith("OUT OF SCOPE"):
            actual = "OUT OF SCOPE"
        else:
            actual = "ANSWER"

        if actual == expected:
            score += 1
            result = "PASS"
        else:
            result = "FAIL"

        print(question, "-", result)

    print("\nScore:", score, "/", len(tests))
    print("Accuracy:", round(score / len(tests) * 100, 2), "%")


def main():
    print("WELCOME TO GROUNDED AI STUDY ASSISTANT")

    total_tokens = 0

    while True:
        print("\n1. Ask a Question")
        print("2. Run Evaluation")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            question = input("Enter your question: ")
            response = assistant(question)

            tokens = count_tokens(question) + count_tokens(response)
            total_tokens += tokens

            print("\nAssistant:", response)
            print("Estimated tokens used:", tokens)

        elif choice == "2":
            run_evaluation()

        elif choice == "3":
            print("Total estimated tokens used:", total_tokens)
            print("Thank you!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()