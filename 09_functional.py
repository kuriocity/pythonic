"""
Functional Programming in Python
---------------------------------
Python supports FP but isn't purely functional. Here's how to use it well.
Run: python 09_functional.py
"""

from functools import reduce, partial, lru_cache
from itertools import chain, starmap
from typing import Callable, TypeVar, Any

T = TypeVar("T")
R = TypeVar("R")

# ============================================================
# 1. HIGHER-ORDER FUNCTIONS — map, filter, reduce
# ============================================================
# JS: arr.map(), arr.filter(), arr.reduce()

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# map — transform each element
squared = list(map(lambda x: x ** 2, nums))
print(f"map: {squared}")

# filter — keep elements matching predicate
evens = list(filter(lambda x: x % 2 == 0, nums))
print(f"filter: {evens}")

# reduce — accumulate to single value
total = reduce(lambda acc, x: acc + x, nums, 0)
print(f"reduce: {total}")

# But honestly, Python has better ways...
# ============================================================
# 2. LIST COMPREHENSIONS — the Pythonic way (PREFER THESE)
# ============================================================
# These are almost always better than map/filter

squared = [x ** 2 for x in nums]
print(f"\nList comp: {squared}")

evens = [x for x in nums if x % 2 == 0]
print(f"Filtered: {evens}")

# Map + filter combined
squared_evens = [x ** 2 for x in nums if x % 2 == 0]
print(f"Combined: {squared_evens}")

# Nested
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [x for row in matrix for x in row]
print(f"Flattened: {flat}")

# Dict and set comprehensions
word_lengths = {word: len(word) for word in ["hello", "world", "python"]}
print(f"Dict comp: {word_lengths}")

unique_chars = {c for word in ["hello", "world"] for c in word}
print(f"Set comp: {unique_chars}")

# ============================================================
# 3. FUNCTION COMPOSITION — pipe-like patterns
# ============================================================
def compose(*functions):
    """Compose functions right-to-left: compose(f, g, x) = f(g(x))"""
    def composed(x):
        result = x
        for f in reversed(functions):
            result = f(result)
        return result
    return composed

def double(x): return x * 2
def add_one(x): return x + 1
def square(x): return x ** 2

# Right to left: square(add_one(double(x)))
transform = compose(square, add_one, double)
print(f"\nCompose (R->L): transform(3) = {transform(3)}")  # 3 -> 6 -> 7 -> 49

# Left to right version (more readable)
def pipe(*functions):
    """Pipe functions left-to-right: pipe(f, g, x) = g(f(x))"""
    def piped(x):
        result = x
        for f in functions:
            result = f(result)
        return result
    return piped

transform_ltr = pipe(double, add_one, square)
print(f"Pipe (L->R): transform(3) = {transform_ltr(3)}")  # 3 -> 6 -> 7 -> 49

# ============================================================
# 4. CLOSURES — functions that remember
# ============================================================
# JS: Same concept — inner function captures outer scope

def make_counter(start: int = 0):
    """Factory function that creates a counter"""
    count = start
    def counter():
        nonlocal count  # Like 'let' in JS closure
        count += 1
        return count
    return counter

counter = make_counter(10)
print(f"\nClosure:")
print(f"  {counter()}, {counter()}, {counter()}")

# make_adder is a closure too
def make_adder(x):
    return lambda y: x + y

add_5 = make_adder(5)
print(f"  add_5(3) = {add_5(3)}")

# ============================================================
# 5. functools — functional utilities
# ============================================================

# partial — pre-fill arguments (like .bind() in JS)
def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)
cube = partial(power, exponent=3)
print(f"\nPartial:")
print(f"  square(5) = {square(5)}")
print(f"  cube(5) = {cube(5)}")

# reduce with initial value
product = reduce(lambda acc, x: acc * x, [1, 2, 3, 4, 5], 1)
print(f"\nReduce (product): {product}")

# ============================================================
# 6. ITERTOOLS — functional programming on iterators
# ============================================================
import itertools

# accumulate — running total (like scan in RxJS)
running_sum = list(itertools.accumulate([1, 2, 3, 4, 5]))
print(f"\naccumulate: {running_sum}")

running_product = list(itertools.accumulate([1, 2, 3, 4, 5], lambda a, b: a * b))
print(f"accumulate (product): {running_product}")

# chain.from_iterable — flatMap equivalent
nested = [[1, 2], [3, 4], [5, 6]]
flat = list(chain.from_iterable(nested))
print(f"chain.from_iterable: {flat}")

# takewhile / dropwhile
nums = [1, 2, 3, 4, 5, 1, 2, 3]
less_than_4 = list(itertools.takewhile(lambda x: x < 4, nums))
from_4 = list(itertools.dropwhile(lambda x: x < 4, nums))
print(f"takewhile(<4): {less_than_4}")
print(f"dropwhile(<4): {from_4}")

# starmap — map with unpacked args
pairs = [(2, 3), (4, 5)]
print(f"starmap(pow): {list(starmap(pow, pairs))}")

# ============================================================
# 7. PATTERN MATCHING — Python 3.10+ (like switch on steroids)
# ============================================================
# JS: switch/case or match proposal

def describe_shape(shape: tuple) -> str:
    match shape:
        case ("circle", radius):
            return f"Circle with radius {radius}"
        case ("rectangle", width, height) if width == height:
            return f"Square with side {width}"
        case ("rectangle", width, height):
            return f"Rectangle {width}x{height}"
        case ("triangle", a, b, c) if a == b == c:
            return f"Equilateral triangle"
        case ("triangle", a, b, c):
            return f"Triangle with sides {a}, {b}, {c}"
        case _:
            return "Unknown shape"

print("\nPattern matching:")
print(f"  {describe_shape(('circle', 5))}")
print(f"  {describe_shape(('rectangle', 4, 4))}")
print(f"  {describe_shape(('rectangle', 4, 6))}")
print(f"  {describe_shape(('triangle', 5, 5, 5))}")

# ============================================================
# 8. RECursion + memoization
# ============================================================
@lru_cache(maxsize=None)
def fibonacci(n: int) -> int:
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print(f"\nFibonacci with @lru_cache:")
print(f"  fib(30) = {fibonacci(30)}")
print(f"  Cache info: {fibonacci.cache_info()}")

# ============================================================
# 9. CHAIN OF RESPONSIBILITY — functional style
# ============================================================
def process_request(request: dict, handlers: list[Callable]) -> dict:
    """Chain handlers — each can modify or short-circuit"""
    result = request
    for handler in handlers:
        result = handler(result)
        if result is None:
            return {"error": "Request rejected"}
    return result

def validate_age(req: dict) -> dict | None:
    if req.get("age", 0) < 18:
        return None
    return req

def add_discount(req: dict) -> dict:
    if req.get("age", 0) >= 65:
        req["discount"] = 0.2
    return req

def apply_tax(req: dict) -> dict:
    req["total"] = req.get("price", 0) * 1.08
    return req

pipeline = [validate_age, add_discount, apply_tax]

print("\nFunctional pipeline:")
result = process_request({"age": 70, "price": 100}, pipeline)
print(f"  Senior: {result}")
result = process_request({"age": 15, "price": 100}, pipeline)
print(f"  Minor: {result}")

# ============================================================
if __name__ == "__main__":
    print("\n✅ All functional programming examples done!")
