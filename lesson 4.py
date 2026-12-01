class Counter:
    def __init__(self, start=0):
        self.start = start

        # твой код

    def increment(self):
        self.start += 1

        # +1

    def reset(self):
        self.start = 0
        # в 0

    def value(self):
        return self.start
        # вернуть текущее значение


c = Counter()
c.increment()
c.increment()
c.increment()
print(c.value())   # 3

c.reset()
print(c.value())   # 0

c2 = Counter(10)   # начальное значение 10
c2.increment()
print(c2.value())  # 11