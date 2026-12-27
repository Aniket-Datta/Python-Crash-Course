# order=True compares the fields from top to bottom, so marks go first
from dataclasses import dataclass


@dataclass(order=True)
class Score:
    marks: int
    name: str


scores = [Score(90, "Asha"), Score(62, "Amit"), Score(75, "Ravi")]

for score in sorted(scores):
    print(score.marks, score.name)   # 62 Amit, 75 Ravi, 90 Asha
