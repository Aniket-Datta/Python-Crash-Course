# Union (|) combines everything from both sets, no duplicates
asha_hobbies = {"reading", "chess", "music"}
ravi_hobbies = {"music", "football", "chess"}

all_hobbies = asha_hobbies | ravi_hobbies
print("All hobbies:", sorted(all_hobbies))
