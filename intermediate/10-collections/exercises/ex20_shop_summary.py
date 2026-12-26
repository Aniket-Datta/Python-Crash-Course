# Summarise a shop's day with namedtuple, Counter and defaultdict
from collections import Counter, defaultdict, namedtuple

Sale = namedtuple("Sale", ["item", "category", "price"])

sales = [
    Sale("pen", "stationery", 10),
    Sale("apple", "food", 20),
    Sale("pen", "stationery", 10),
    Sale("notebook", "stationery", 45),
    Sale("bread", "food", 40),
]

items_sold = Counter(sale.item for sale in sales)

earned = defaultdict(int)
for sale in sales:
    earned[sale.category] += sale.price

best_item, times = items_sold.most_common(1)[0]
print(f"Sales today: {len(sales)}")
print(f"Best seller: {best_item} ({times} sold)")
for category, amount in earned.items():
    print(f"{category}: Rs {amount}")
print(f"Total: Rs {sum(earned.values())}")   # Total: Rs 125
