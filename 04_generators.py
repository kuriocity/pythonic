"""
Generators & Iterators
----------------------
Lazy evaluation — Python's superpower for memory efficiency.
Run: python 04_generators.py
"""

import itertools
import sys

# ============================================================
# 1. GENERATOR FUNCTION — yield instead of return
# ============================================================
# JS: Generators exist too (function*), but Python's are more integrated

def count_up_to(n):
    """Generates numbers from 1 to n, one at a time"""
    print(f"  Starting generator up to {n}")
    i = 1
    while i <= n:
        yield i  # Pauses here, returns value, waits for next()
        i += 1
    print(f"  Generator finished")

print("Generator function:")
gen = count_up_to(3)  # Nothing prints yet! Generator is created but not run
print(f"  Created generator: {gen}")
print(f"  Type: {type(gen)}")

# Pull values one at a time
print(f"  next: {next(gen)}")
print(f"  next: {next(gen)}")
print(f"  next: {next(gen)}")
# next(gen)  # Would raise StopIteration

# ============================================================
# 2. GENERATOR EXPRESSION — like list comp but lazy
# ============================================================
# List comprehension: creates entire list in memory
list_comp = [x**2 for x in range(1000)]
print(f"\nList comp size: {sys.getsizeof(list_comp)} bytes")

# Generator expression: creates generator, one item at a time
gen_exp = (x**2 for x in range(1000))
print(f"Gen expression size: {sys.getsizeof(gen_exp)} bytes")
print(f"  Same size regardless of how many items!")

# Use it
print(f"  Sum of squares: {sum(x**2 for x in range(100))}")

# ============================================================
# 3. PIPELINE — chain generators for data processing
# ============================================================
def read_data():
    """Simulates reading large file line by line"""
    data = [
        "Alice,30,Engineering",
        "Bob,25,Marketing",
        "Charlie,35,Engineering",
        "Diana,28,Sales",
        "Eve,32,Engineering",
    ]
    for line in data:
        yield line.strip()

def parse_records(lines):
    """Parses CSV lines into dicts"""
    for line in lines:
        name, age, dept = line.split(",")
        yield {"name": name, "age": int(age), "dept": dept}

def filter_dept(records, dept):
    """Filters records by department"""
    for record in records:
        if record["dept"] == dept:
            yield record

def format_output(records):
    """Formats records for display"""
    for record in records:
        yield f"{record['name']} ({record['age']})"

# Pipeline — each step is lazy, nothing runs until you iterate
pipeline = format_output(
    filter_dept(
        parse_records(
            read_data()
        ),
        "Engineering"
    )
)

print("\nGenerator pipeline (lazy processing):")
for item in pipeline:
    print(f"  {item}")

# ============================================================
# 4. itertools — iterator algebra (this is AMAZING)
# ============================================================
print("\nitertools:")

# chain — flatten multiple iterables
a = [1, 2, 3]
b = [4, 5, 6]
c = [7, 8, 9]
flattened = list(itertools.chain(a, b, c))
print(f"  chain: {flattened}")

# islice — like arr.slice() but for any iterator
def infinite_counter():
    n = 0
    while True:
        yield n
        n += 1

first_ten = list(itertools.islice(infinite_counter(), 10))
print(f"  islice of infinite: {first_ten}")

# groupby — like SQL GROUP BY
data = [("A", 1), ("A", 2), ("B", 3), ("B", 4), ("A", 5)]
# IMPORTANT: data must be sorted by the grouping key!
data.sort(key=lambda x: x[0])
for key, group in itertools.groupby(data, key=lambda x: x[0]):
    print(f"  groupby {key}: {list(group)}")

# product — cartesian product (like nested for loops)
colors = ["red", "blue"]
sizes = ["S", "M", "L"]
combos = list(itertools.product(colors, sizes))
print(f"  product: {combos}")

# permutations & combinations
items = ["a", "b", "c"]
print(f"  permutations(2): {list(itertools.permutations(items, 2))}")
print(f"  combinations(2): {list(itertools.combinations(items, 2))}")

# starmap — map with unpacking
pairs = [(2, 3), (4, 5), (6, 7)]
print(f"  starmap(pow): {list(itertools.starmap(pow, pairs))}")

# compress — filter by boolean mask
data = ["a", "b", "c", "d", "e"]
mask = [1, 0, 1, 0, 1]
print(f"  compress: {list(itertools.compress(data, mask))}")

# ============================================================
# 5. ITERATOR PROTOCOL — __iter__ and __next__
# ============================================================
class Countdown:
    """Custom iterator class"""
    def __init__(self, start):
        self.start = start

    def __iter__(self):
        """Returns the iterator object (self)"""
        return self

    def __next__(self):
        """Returns next value or raises StopIteration"""
        if self.start <= 0:
            raise StopIteration
        self.start -= 1
        return self.start + 1

print("\nCustom iterator:")
for num in Countdown(5):
    print(f"  {num}", end=" ")
print()

# ============================================================
# 6. GENERATOR-BASED CONTEXT MANAGER (bonus!)
# ============================================================
from contextlib import contextmanager

@contextmanager
def timer(label):
    """A generator-based context manager"""
    start = time.time()
    print(f"  [{label}] Starting...")
    try:
        yield  # Control passes to the 'with' block
    finally:
        elapsed = time.time() - start
        print(f"  [{label}] Done in {elapsed:.4f}s")

import time

print("\nGenerator context manager:")
with timer("Operation"):
    time.sleep(0.1)

# ============================================================
# 7. send() and close() — advanced generator features
# ============================================================
def accumulator():
    """Generator that receives values via send()"""
    total = 0
    while True:
        value = yield total
        if value is None:
            break
        total += value

print("\nGenerator send():")
acc = accumulator()
next(acc)  # Prime the generator (run to first yield)
print(f"  Initial: {acc.send(10)}")   # total = 10
print(f"  After 5: {acc.send(5)}")    # total = 15
print(f"  After 3: {acc.send(3)}")    # total = 18
acc.close()

# ============================================================
# 8. yield from — delegating to sub-generators
# ============================================================
def flatten(nested_list):
    """Recursively flattens nested lists"""
    for item in nested_list:
        if isinstance(item, list):
            yield from flatten(item)  # Delegate to sub-generator
        else:
            yield item

nested = [1, [2, 3, [4, 5]], [6, [7, [8, [9]]]]]
print(f"\nyield from (flatten): {list(flatten(nested))}")

# ============================================================
if __name__ == "__main__":
    print("\n✅ All generator examples done!")
