# add() puts an item in; discard() removes it without erroring if missing
s = {1, 2}
s.add(3)
s.add(4)
s.discard(2)
s.discard(99)  # not there, but discard stays quiet

print(sorted(s))
