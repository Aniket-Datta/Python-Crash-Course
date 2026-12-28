# map runs a function on every item; list() shows the results
prices = [100, 250, 40]

raised = list(map(lambda price: price * 110 / 100, prices))
print(raised)   # [110.0, 275.0, 44.0]

same = [price * 110 / 100 for price in prices]   # a comprehension does the same
print(raised == same)   # True
