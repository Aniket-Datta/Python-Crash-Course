# update() adds many items at once (from a list or another set)
s = {1, 2}
s.update([3, 4, 5])
s.update({5, 6})  # 5 is already there, so it stays once

print(sorted(s))
