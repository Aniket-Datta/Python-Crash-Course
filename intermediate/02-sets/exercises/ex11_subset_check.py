# <= checks if every item of one set is also in another (subset)
beginner = {"print", "variables"}
all_topics = {"print", "variables", "loops", "functions"}

print("beginner is a subset:", beginner <= all_topics)
print("all_topics is a subset of beginner:", all_topics <= beginner)
