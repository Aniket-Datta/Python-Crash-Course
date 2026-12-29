# The value after yield is what "as" receives
from contextlib import contextmanager


@contextmanager
def shopping_list(shop):
    items = []
    try:
        yield items
    finally:
        print(f"Buy at the {shop}: {', '.join(items)}")


with shopping_list("market") as items:
    items.append("rice")
    items.append("apples")
    print("Items so far:", len(items))   # 2
