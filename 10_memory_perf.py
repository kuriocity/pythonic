"""
Memory, Performance & Internals
-------------------------------
Understanding Python under the hood.
Run: python 10_memory_perf.py
"""

import sys
import sys
import time
import gc
import tracemalloc
from typing import Generator

# ============================================================
# 1. OBJECT IDENTITY vs EQUALITY
# ============================================================
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print("Identity vs Equality:")
print(f"  a == b: {a == b}")      # True  — same content
print(f"  a is b: {a is b}")      # False — different objects
print(f"  a is c: {a is c}")      # True  — same object!

# Small integer caching (-5 to 256)
x = 256
y = 256
print(f"  256 is 256: {x is y}")  # True — cached!

x = 257
y = 257
print(f"  257 is 257: {x is y}")  # May be False! Not guaranteed

# String interning
s1 = "hello"
s2 = "hello"
print(f"  'hello' is 'hello': {s1 is s2}")  # True — interned!

s1 = "hello world!"  # With space, not interned
s2 = "hello world!"
print(f"  'hello world!' is 'hello world!': {s1 is s2}")  # May be False

# ============================================================
# 2. MEMORY SIZE of objects
# ============================================================
print("\nMemory sizes:")
print(f"  None: {sys.getsizeof(None)} bytes")
print(f"  True: {sys.getsizeof(True)} bytes")
print(f"  42: {sys.getsizeof(42)} bytes")
print(f"  3.14: {sys.getsizeof(3.14)} bytes")
print(f"  '': {sys.getsizeof('')} bytes")
print(f"  'a': {sys.getsizeof('a')} bytes")
print(f"  'hello': {sys.getsizeof('hello')} bytes")
print(f"  []: {sys.getsizeof([])} bytes")
print(f"  [1]: {sys.getsizeof([1])} bytes")
print(f"  {{}}: {sys.getsizeof({})} bytes")
print(f"  set(): {sys.getsizeof(set())} bytes")

# List vs generator for memory
list_size = sys.getsizeof([x ** 2 for x in range(1000)])
gen_size = sys.getsizeof(x ** 2 for x in range(1000))
print(f"\n  List of 1000 squares: {list_size} bytes")
print(f"  Generator of 1000 squares: {gen_size} bytes")

# ============================================================
# 3. tracemalloc — find memory leaks
# ============================================================
tracemalloc.start()

# Allocate some memory
data = [dict(zip(range(10), range(10))) for _ in range(1000)]

snapshot = tracemalloc.take_snapshot()
top_stats = snapshot.statistics('lineno')

print("\nTop 3 memory allocations:")
for stat in top_stats[:3]:
    print(f"  {stat}")

tracemalloc.stop()

# ============================================================
# 4. gc module — garbage collector
# ============================================================
print(f"\nGarbage collector:")
print(f"  GC enabled: {gc.isenabled()}")
print(f"  GC thresholds: {gc.get_threshold()}")
print(f"  GC counts: {gc.get_count()}")

# Force garbage collection
gc.collect()
print(f"  After collect: {gc.get_count()}")

# ============================================================
# 5. STRING INTERNING — Python caches small strings
# ============================================================
# sys.intern() forces interning for performance
import sys

names = ["alice", "bob", "charlie"] * 10000

# Without interning (uses more memory)
names_normal = [f"user_{i % 3}" for i in range(30000)]

# With interning
names_interned = [sys.intern(f"user_{i % 3}") for i in range(30000)]

print(f"\nString interning:")
print(f"  Without: {sum(sys.getsizeof(n) for n in names_normal)} bytes")
print(f"  With: {sum(sys.getsizeof(n) for n in names_interned)} bytes")

# ============================================================
# 6. __sizeof__ and __slots__ — memory optimization
# ============================================================
class WithDict:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class WithSlots:
    __slots__ = ('x', 'y')
    def __init__(self, x, y):
        self.x = x
        self.y = y

d = WithDict(1, 2)
s = WithSlots(1, 2)

print(f"\n__slots__ memory savings:")
print(f"  With __dict__: {sys.getsizeof(d) + sys.getsizeof(d.__dict__)} bytes")
print(f"  With __slots__: {sys.getsizeof(s)} bytes")

# ============================================================
# 7. ITERATOR EFFICIENCY — lazy vs eager
# ============================================================
def eager_process(n):
    """Creates all data upfront"""
    data = [i ** 2 for i in range(n)]
    return [x + 1 for x in data]

def lazy_process(n):
    """Processes one item at a time"""
    return (i ** 2 + 1 for i in range(n))

n = 1_000_000

# Measure memory
tracemalloc.start()

result = eager_process(n)
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
print(f"\nEager processing (n={n:,}):")
print(f"  Peak memory: {peak / 1024 / 1024:.2f} MB")

tracemalloc.start()
result = list(lazy_process(n))
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
print(f"Lazy processing (n={n:,}):")
print(f"  Peak memory: {peak / 1024 / 1024:.2f} MB")

# ============================================================
# 8. BENCHMARKING — time.perf_counter is best
# ============================================================
def benchmark(func, *args, iterations=1000, **kwargs):
    """Simple benchmark function"""
    start = time.perf_counter()
    for _ in range(iterations):
        func(*args, **kwargs)
    elapsed = time.perf_counter() - start
    return elapsed / iterations

# Benchmark different approaches
list_comp_time = benchmark(lambda: [x ** 2 for x in range(1000)])
gen_exp_time = benchmark(lambda: list(x ** 2 for x in range(1000)))
map_time = benchmark(lambda: list(map(lambda x: x ** 2, range(1000))))

print(f"\nBenchmark (1000 items, avg per call):")
print(f"  List comp: {list_comp_time*1000:.3f}ms")
print(f"  Gen expr: {gen_exp_time*1000:.3f}ms")
print(f"  map(): {map_time*1000:.3f}ms")

# ============================================================
# 9. COPY vs REFERENCE — be careful!
# ============================================================
print("\nCopy vs Reference:")
original = {"a": [1, 2, 3], "b": [4, 5, 6]}

# Assignment = reference (not copy)
reference = original
reference["a"][0] = 999
print(f"  Modified reference, original: {original['a'][0]}")  # 999!

# Shallow copy
import copy
original = {"a": [1, 2, 3], "b": [4, 5, 6]}
shallow = copy.copy(original)
shallow["a"][0] = 888
print(f"  Modified shallow, original: {original['a'][0]}")  # 888! Still shared!

# Deep copy
original = {"a": [1, 2, 3], "b": [4, 5, 6]}
deep = copy.deepcopy(original)
deep["a"][0] = 777
print(f"  Modified deep, original: {original['a'][0]}")  # 1! Independent!

# ============================================================
# 10. SLOTS + __weakref__ — for large-scale object creation
# ============================================================
import tracemalloc

class HeavyWithoutSlots:
    def __init__(self, data):
        self.data = data
        self.metadata = {}
        self.cache = []

class HeavyWithSlots:
    __slots__ = ('data', 'metadata', 'cache')
    def __init__(self, data):
        self.data = data
        self.metadata = {}
        self.cache = []

# Create many instances
tracemalloc.start()
instances_no_slots = [HeavyWithoutSlots(i) for i in range(10000)]
_, peak_no_slots = tracemalloc.get_traced_memory()
del instances_no_slots
gc.collect()

tracemalloc.start()
instances_with_slots = [HeavyWithSlots(i) for i in range(10000)]
_, peak_with_slots = tracemalloc.get_traced_memory()

print(f"\n10,000 instances:")
print(f"  Without __slots__: {peak_no_slots / 1024:.1f} KB")
print(f"  With __slots__: {peak_with_slots / 1024:.1f} KB")

# ============================================================
if __name__ == "__main__":
    print("\n✅ All memory/performance examples done!")
