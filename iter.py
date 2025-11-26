import random

class ZeroOne:
    def __init__(self):
        self.value = 0

    def __iter__(self):
        return self

    def __next__(self):
        v = self.value
        self.value = 1 - self.value  
        return v

class Directions:
    def __iter__(self):
        return self

    def __next__(self):
        return random.choice(("N", "E", "S", "W"))

class Weekday:
    def __init__(self):
        self.value = 0

    def __iter__(self):
        return self

    def __next__(self):
        v = self.value
        self.value = (self.value + 1) % 7
        return v


first = ZeroOne()
for _ in range(6):
    print(next(first), end=" ")

print()

second = Directions()
for _ in range(5):
    print(next(second), end="")

print()

third = Weekday()
for _ in range(10):
    print(next(third), end=" ")



