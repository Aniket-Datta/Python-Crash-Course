# Two sets share nothing when their intersection is empty
team_a = {"asha", "ravi"}
team_b = {"meera", "john"}
print(not (team_a & team_b))   # True - no shared members
