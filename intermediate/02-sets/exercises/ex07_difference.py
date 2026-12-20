# Difference (-) keeps items in a that are NOT in b
all_tasks = {"wash", "cook", "study", "sleep"}
done = {"cook", "sleep"}

todo = all_tasks - done
print("Still to do:", sorted(todo))
