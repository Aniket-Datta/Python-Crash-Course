# A 4-question quiz with simulated answers
questions = [
    ("Capital of France?", "paris"),
    ("2 + 2 = ?", "4"),
    ("Python keyword to repeat?", "while"),
    ("Opposite of True?", "false"),
]
given_answers = ["paris", "5", "while", "false"]

score = 0
for i in range(len(questions)):
    question, correct = questions[i]
    answer = given_answers[i]
    print(f"Q: {question}  You: {answer}")
    if answer == correct:
        score += 1

print(f"Final score: {score}/{len(questions)}")
