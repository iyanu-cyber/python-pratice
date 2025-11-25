QUESTION = "question"
OPTIONS = "options"
ANSWER = "answer"

print("--- Quiz Game ---\n")

quiz_questions = [
    {
        QUESTION: "What is the capital of Nigeria?",
        OPTIONS: ["A. Lagos", "B. Abuja", "C. Port Harcourt", "D. Benin"],
        ANSWER: "B"
    },
    {
        QUESTION: "Which planet is called the Red Planet?",
        OPTIONS: ["A. Earth", "B. Mars", "C. Venus", "D. Jupiter"],
        ANSWER: "B"
    },
]

score = 0

for i, question in enumerate(quiz_questions, start=1):
    print(f"\nQuestion {i}: {question[QUESTION]}\n")

    for option in question[OPTIONS]:
        print(option)

    while True:
        user_answer = input("\nYour answer (A/B/C/D): ").strip().upper()
        if user_answer in ["A", "B", "C", "D"]:
            break
        print("Invalid choice! Please enter A, B, C, or D.")

    if user_answer == question[ANSWER]:
        score += 1
        print("✔️ Correct!")
    else:
        print("❌ Wrong!")
        print(f"Correct answer: {question[ANSWER]}")

print(f"\nYour final score is: {score} out of {len(quiz_questions)}")
print("Thanks for playing!")
