"""Small stand-in for Python's random module, enough for these lessons."""
from browser import self as _w
def random(): return _w.pyrand()
def randint(a, b):
    if b < a: raise ValueError("empty range for randint()")
    return a + int(random() * (b - a + 1))
def randrange(a, b=None, step=1):
    if b is None: a, b = 0, a
    return a + step * int(random() * ((b - a + step - 1) // step))
def uniform(a, b): return a + (b - a) * random()
def choice(seq):
    if not len(seq): raise IndexError("Cannot choose from an empty sequence")
    return seq[int(random() * len(seq))]
def shuffle(x):
    for i in reversed(range(1, len(x))):
        j = int(random() * (i + 1)); x[i], x[j] = x[j], x[i]
def sample(population, k):
    if k < 0 or k > len(population): raise ValueError("Sample larger than population or is negative")
    p = list(population); shuffle(p); return p[:k]
def choices(population, k=1): return [choice(population) for _ in range(k)]
def seed(*a): pass
