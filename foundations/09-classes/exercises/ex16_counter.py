class Counter:
    def __init__(self, start=0):
        self.value = start

    def increment(self, step=1):
        self.value += step

    def decrement(self, step=1):
        self.value -= step

    def reset(self):
        self.value = 0

    def show(self):
        print("Counter:", self.value)


c = Counter()
c.increment()
c.increment(5)
c.decrement(2)
c.show()
c.reset()
c.show()
