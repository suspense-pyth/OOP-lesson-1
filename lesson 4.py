class Counter:
    def __init__(self, start=0):
        self.start = start



    def increment(self):
        self.start += 1



    def reset(self):
        self.start = 0


    def value(self):
        return self.start



c = Counter()
c.increment()
c.increment()
c.increment()
print(c.value())

c.reset()
print(c.value())

c2 = Counter(10)
c2.increment()
print(c2.value())