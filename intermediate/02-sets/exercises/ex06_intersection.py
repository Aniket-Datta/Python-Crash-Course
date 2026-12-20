# Intersection (&) keeps only items in BOTH sets
asha_friends = {"dev", "meera", "kabir"}
ravi_friends = {"meera", "kabir", "sana"}

common = asha_friends & ravi_friends
print("Common friends:", sorted(common))
