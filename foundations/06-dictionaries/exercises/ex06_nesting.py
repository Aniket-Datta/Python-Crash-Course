students = [
    {"name": "Asha", "score": 92, "skills": ["Python", "Git"]},
    {"name": "Ben", "score": 85, "skills": ["Python", "SQL"]},
    {"name": "Chloe", "score": 88, "skills": ["Git", "SQL"]},
]

for student in students:
    print(student["name"], "- score:", student["score"])
    print("  top skill:", student["skills"][0])
