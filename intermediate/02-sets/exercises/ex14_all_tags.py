# Every tag across three articles: chain unions (|)
a1 = {"python", "lists"}
a2 = {"python", "loops"}
a3 = {"functions", "loops"}

all_tags = a1 | a2 | a3
print("All tags:", sorted(all_tags))
