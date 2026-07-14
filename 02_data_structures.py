"""
Advanced Data Structures & Operations
--------------------------------------
Python's collections module and data manipulation tricks.
Run: python 02_data_structures.py
"""

from collections import (
    defaultdict, OrderedDict, Counter, deque,
    namedtuple, ChainMap
)
from typing import NamedTuple
from dataclasses import dataclass
import heapq
import bisect

# ============================================================
# 1. defaultdict — never check if key exists again
# ============================================================
# JS equivalent: You'd need lodash's _.get or manual checks

# Group items by first letter
words = ["apple", "banana", "avocado", "blueberry", "cherry", "cantaloupe"]
grouped = defaultdict(list)
for word in words:
    grouped[word[0]].append(word)

print("Grouped by first letter:")
for letter, group in sorted(grouped.items()):
    print(f"  {letter}: {group}")

# Count with defaultdict(int) — like Map with default 0
text = "hello world hello python world hello"
word_count = defaultdict(int)
for word in text.split():
    word_count[word] += 1
print(f"\nWord count: {dict(word_count)}")

# ============================================================
# 2. Counter — built-in frequency counter
# ============================================================
# JS: You'd need a reduce or manual counting
c = Counter("mississippi")
print(f"\nCounter: {c}")
print(f"Most common 3: {c.most_common(3)}")

# Counter from iterable
friends = ["Alice", "Bob", "Alice", "Charlie", "Bob", "Alice"]
print(f"Friend frequency: {Counter(friends)}")

# Math with counters
a = Counter(x=4, y=2, z=1)
b = Counter(x=1, y=3)
print(f"Counter add: {a + b}")
print(f"Counter subtract: {a - b}")

# ============================================================
# 3. deque — double-ended queue
# ============================================================
# JS: Array with push/unshift is O(n), deque is O(1) for both ends
dq = deque([1, 2, 3])

dq.append(4)       # right end — like arr.push
dq.appendleft(0)   # left end — like arr.unshift but O(1)!
print(f"Deque: {dq}")

dq.pop()            # right end — like arr.pop
dq.popleft()        # left end — like arr.shift but O(1)!
print(f"After pops: {dq}")

# Rotating! JS has nothing like this
dq = deque([1, 2, 3, 4, 5])
dq.rotate(2)
print(f"Rotated right 2: {dq}")
dq.rotate(-2)
print(f"Rotated left 2: {dq}")

# Fixed-size deque (like a sliding window)
window = deque(maxlen=3)
for i in range(5):
    window.append(i)
    print(f"  Window after adding {i}: {list(window)}")

# ============================================================
# 4. namedtuple — immutable structs before dataclasses existed
# ============================================================
Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(f"\nPoint: x={p.x}, y={p.y}")
print(f"Tuple? {isinstance(p, tuple)}")  # Yes, it's actually a tuple!

# _replace creates a new one (immutable)
p2 = p._replace(x=10)
print(f"Original: {p}, Modified: {p2}")

# ============================================================
# 5. dataclass — the modern way (Python 3.7+)
# ============================================================
@dataclass
class User:
    name: str
    age: int
    email: str = "unknown"

    @property
    def is_adult(self) -> bool:
        return self.age >= 18

u = User("Alice", 30, "alice@example.com")
print(f"\nUser: {u}")  # Auto-generated __repr__
print(f"Equal? {u == User('Alice', 30, 'alice@example.com')}")  # Auto __eq__
print(f"Adult? {u.is_adult}")

# Frozen dataclass = immutable
@dataclass(frozen=True)
class Config:
    host: str
    port: int

config = Config("localhost", 8080)
# config.port = 9000  # FrozenInstanceError!

# ============================================================
# 6. heapq — heap/priority queue
# ============================================================
# JS: No built-in heap, you'd use a library

nums = [5, 1, 8, 3, 2, 7]
heapq.heapify(nums)  # In-place, O(n)
print(f"\nHeap: {nums}")

heapq.heappush(nums, 0)
print(f"After push 0: {nums}")

smallest = heapq.heappop(nums)
print(f"Popped smallest: {smallest}, remaining: {nums}")

# Top N — way faster than sorting full list
scores = [45, 78, 23, 91, 34, 67, 12, 89, 56]
top3 = heapq.nlargest(3, scores)
bottom3 = heapq.nsmallest(3, scores)
print(f"Top 3: {top3}")
print(f"Bottom 3: {bottom3}")

# ============================================================
# 7. bisect — binary search on sorted lists
# ============================================================
# JS: Manual binary search implementation needed
sorted_list = [10, 20, 30, 40, 50, 60]

# Find insertion point
pos = bisect.bisect_left(sorted_list, 35)
print(f"\n35 would go at index: {pos}")

pos = bisect.bisect_right(sorted_list, 30)
print(f"30 (right) would go at index: {pos}")

# Insert maintaining sorted order
bisect.insort(sorted_list, 25)
print(f"After insort 25: {sorted_list}")

# ============================================================
# 8. dict tricks — ordered by insertion (Python 3.7+)
# ============================================================
# JS: Object keys order is technically insertion-ordered too

d = {"banana": 3, "apple": 1, "cherry": 2}

# Merge with | operator (Python 3.9+)
d1 = {"a": 1, "b": 2}
d2 = {"b": 3, "c": 4}
merged = d1 | d2
print(f"\nMerged: {merged}")  # {'a': 1, 'b': 3, 'c': 4}

# setdefault — like JS but returns the value
cache = {}
key = "user:1"
value = cache.setdefault(key, {"name": "Alice"})
print(f"setdefault: {value}")
print(f"Cache: {cache}")

# ============================================================
# 9. set operations — Set Algebra
# ============================================================
a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}

print(f"\nUnion: {a | b}")           # {1,2,3,4,5,6,7,8}
print(f"Intersection: {a & b}")      # {4,5}
print(f"Difference: {a - b}")        # {1,2,3}
print(f"Symmetric diff: {a ^ b}")    # {1,2,3,6,7,8}

# frozenset — immutable set (can be dict key or set member)
fs = frozenset([1, 2, 3])
print(f"Frozenset: {fs}")

# ============================================================
# 10. ChainMap — merge dicts without merging
# ============================================================
# Like a "scope chain" — first dict wins
defaults = {"color": "red", "size": "medium", "verbose": False}
user_config = {"color": "blue"}
env_config = {"verbose": True}

config = ChainMap(env_config, user_config, defaults)
print(f"\nChainMap:")
print(f"  color: {config['color']}")       # blue (user wins)
print(f"  size: {config['size']}")          # medium (from defaults)
print(f"  verbose: {config['verbose']}")    # True (env wins)

# ============================================================
if __name__ == "__main__":
    print("\n✅ All data structure examples done!")
