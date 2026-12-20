# Tags shared by both articles: use intersection (&)
article1 = {"python", "beginner", "tutorial"}
article2 = {"python", "advanced", "tutorial"}

shared = article1 & article2
print("Shared tags:", sorted(shared))
