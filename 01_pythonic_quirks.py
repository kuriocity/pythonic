"""
Pythonic Idioms & Quirks
------------------------
Things that will feel weird coming from JS/Node.
Run: python 01_pythonic_quirks.py
"""

# ============================================================
# 1. SWAP without temp variable
# ============================================================
a, b = 1, 2
a, b = b, a
print(f"Swap: a={a}, b={b}")

# JS equivalent: [a, b] = [b, a] — Python had this pattern first

# ============================================================
# 2. UNPACKING everywhere
# ============================================================
first, *middle, last = [1, 2, 3, 4, 5]
print(f"Unpack: first={first}, middle={middle}, last={last}")

# This works with any iterable
head, *tail = range(5)
print(f"Range unpack: head={head}, tail={list(tail)}")

# Nested unpacking
(a, b), (c, d) = (1, 2), (3, 4)
print(f"Nested: a={a}, b={b}, c={c}, d={d}")

# ============================================================
# 3. ENUMERATE — Python's way (no index hacking)
# ============================================================
fruits = ["apple", "banana", "cherry"]

# JS: fruits.forEach((f, i) => ...)
for i, fruit in enumerate(fruits):
    print(f"  {i}: {fruit}")

# Starting from a different index
for i, fruit in enumerate(fruits, start=10):
    print(f"  {i}: {fruit}")

# ============================================================
# 4. ZIP — merge iterables like parallel arrays
# ============================================================
names = ["Alice", "Bob", "Charlie"]
scores = [85, 92, 78]
grades = ["A", "A", "B"]

# JS doesn't have a clean zip — you'd use map or reduce
for name, score, grade in zip(names, scores, grades):
    print(f"  {name} got {score} ({grade})")

# Dict from two lists (like Object.fromEntries + zip)
mapping = dict(zip(names, scores))
print(f"Dict from zip: {mapping}")

# ============================================================
# 5. CHAIN COMPARISONS — no && needed
# ============================================================
x = 5

# JS: x > 0 && x < 10
if 0 < x < 10:
    print(f"{x} is between 0 and 10")

# You can chain as many as you want
y = 3
if 0 < y < 10 < 100:
    print("Chained comparison works!")

# Even wilder
if 1 < 2 < 3 < 4:
    print("Multi-chain: 1 < 2 < 3 < 4 is True")

# ============================================================
# 6. ELSE on loops — yes, really
# ============================================================
# The 'else' block runs if the loop completes WITHOUT a 'break'
for n in range(2, 10):
    for x in range(2, n):
        if n % x == 0:
            print(f"  {n} = {x} * {n // x}")
            break
    else:
        # Only runs if no break happened
        print(f"  {n} is prime")

# ============================================================
# 7. TERNARY / CONDITIONAL EXPRESSION
# ============================================================
age = 20

# JS: age >= 18 ? "adult" : "minor"
status = "adult" if age >= 18 else "minor"
print(f"Status: {status}")

# Nested (dont do this, but good to know)
tier = "gold" if age > 30 else "silver" if age > 20 else "bronze"
print(f"Tier: {tier}")

# ============================================================
# 8. ANY / ALL — beautiful boolean logic
# ============================================================
nums = [2, 4, 6, 8, 10]
odd_nums = [1, 3, 5, 7, 9]
mixed = [1, 2, 3, 4, 5]

print(f"All even? {all(n % 2 == 0 for n in nums)}")
print(f"All even? {all(n % 2 == 0 for n in odd_nums)}")
print(f"Any even? {any(n % 2 == 0 for n in mixed)}")

# JS equivalent: nums.every(n => n % 2 === 0) / nums.some(...)

# ============================================================
# 9. DICTIONARY COMPREHENSIONS (like Object.fromEntries on steroids)
# ============================================================
# Create dict from list
squares = {x: x**2 for x in range(1, 6)}
print(f"Squares: {squares}")

# Filter dict
evens = {k: v for k, v in squares.items() if v % 2 == 0}
print(f"Even squares: {evens}")

# Swap keys and values
inverted = {v: k for k, v in squares.items()}
print(f"Inverted: {inverted}")

# ============================================================
# 10. F-STRINGS — string interpolation on steroids
# ============================================================
name = "Python"
version = 3.12

# Basic
print(f"Hello {name} {version}")

# Expressions inside
print(f"{name.upper()} is {'awesome' if version > 3 else 'old'}")

# Debugging shorthand (Python 3.8+) — THIS IS HUGE
x = 42
print(f"{x = }")  # prints: x = 42
print(f"{x + 1 = }")  # prints: x + 1 = 43

# Formatting
pi = 3.14159265
print(f"Pi to 2 decimals: {pi:.2f}")
print(f"Pi to 4 decimals: {pi:.4f}")
print(f"Binary: {42:b}")
print(f"Hex: {255:x}")
print(f"Padded: {42:05d}")

# ============================================================
# 11. THE _, __, __name__ CONVENTIONS
# ============================================================
# _ = throwaway variable (like in JS but more used)
for _ in range(3):
    print("  Repeat me")

# Single leading _ = "private by convention"
class Foo:
    def __init__(self):
        self.public = 1
        self._private = 2  # don't touch from outside
        self.__mangled = 3  # name mangling (actually private)

f = Foo()
print(f"Public: {f.public}")
print(f"Private (ok): {f._private}")
# print(f"Mangled: {f.__mangled)  # AttributeError!
print(f"Mangled (ok): {f._Foo__mangled}")

# __name__ guard — like if (require.main === module) in Node
if __name__ == "__main__":
    print("\n✅ All pythonic quirks demonstrated!")
