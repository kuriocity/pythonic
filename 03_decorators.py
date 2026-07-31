"""
Decorators & Metaprogramming
-----------------------------
The heart of Python's "magic". JS has nothing like this.
Run: python 03_decorators.py
"""

import functools
import time
import json
from typing import Callable, Any

# ============================================================
# 1. BASIC DECORATOR — a function that wraps a function
# ============================================================
# JS equivalent: Higher-order functions, but Python has @ syntax sugar

def timer(func):
    @functools.wraps(func)  # Preserves original function metadata!
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"  ⏱ {func.__name__} took {elapsed:.4f}s")
        return result
    return wrapper

@timer
def slow_add(a, b):
    time.sleep(0.1)
    return a + b

print("Basic decorator:")
result = slow_add(1, 2)
print(f"  Result: {result}")
print(f"  Function name preserved: {slow_add.__name__}")

# ============================================================
# 2. DECORATORS WITH ARGUMENTS — need 3 levels of nesting
# ============================================================
def retry(max_attempts: int = 3, delay: float = 1.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"  Attempt {attempt} failed: {e}")
                    if attempt < max_attempts:
                        time.sleep(delay)
            raise RuntimeError(f"All {max_attempts} attempts failed")
        return wrapper
    return decorator

@retry(max_attempts=3, delay=0.1)
def unreliable_function():
    import random
    if random.random() < 0.7:
        raise ValueError("Random failure!")
    return "Success!"

print("\nDecorator with args:")
try:
    result = unreliable_function()
    print(f"  Result: {result}")
except RuntimeError as e:
    print(f"  Final failure: {e}")

# ============================================================
# 3. CLASS AS DECORATOR — using __call__
# ============================================================
class CountCalls:
    def __init__(self, func):
        functools.update_wrapper(self, func)
        self.func = func
        self.count = 0

    def __call__(self, *args, **kwargs):
        self.count += 1
        print(f"  {self.func.__name__} called {self.count} times")
        return self.func(*args, **kwargs)

@CountCalls
def say_hello(name):
    print(f"  Hello, {name}!")

print("\nClass decorator:")
say_hello("Alice")
say_hello("Bob")
say_hello("Charlie")

# ============================================================
# 4. PROPERTY DECORATORS — Python's getters/setters
# ============================================================
# JS: class with get/set syntax, but Python's are more powerful

class Temperature:
    def __init__(self, celsius=0):
        self._celsius = celsius

    @property
    def celsius(self):
        """Getter — accessed like an attribute, not a method"""
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        """Setter — with validation!"""
        if value < -273.15:
            raise ValueError("Temperature below absolute zero!")
        self._celsius = value

    @property
    def fahrenheit(self):
        """Computed property"""
        return self._celsius * 9/5 + 32

print("\nProperty decorator:")
t = Temperature(100)
print(f"  C: {t.celsius}, F: {t.fahrenheit}")
t.celsius = 0
print(f"  C: {t.celsius}, F: {t.fahrenheit}")

# ============================================================
# 5. FUNCTOOLS — utility decorators
# ============================================================

# lru_cache — memoization (like React's useMemo but for any function)
@functools.lru_cache(maxsize=128)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print("\n@lru_cache memoization:")
print(f"  fib(30) = {fibonacci(30)}")
print(f"  Cache info: {fibonacci.cache_info()}")

# partial — like .bind() in JS but more powerful
def power(base, exponent):
    return base ** exponent

square = functools.partial(power, exponent=2)
cube = functools.partial(power, exponent=3)
print(f"\n@partial:")
print(f"  square(5) = {square(5)}")
print(f"  cube(5) = {cube(5)}")

# singledispatch — function overloading by type
@functools.singledispatch
def process(value):
    raise TypeError(f"Cannot process {type(value)}")

@process.register(int)
def _(value):
    return f"Integer: {value * 2}"

@process.register(str)
def _(value):
    return f"String: {value.upper()}"

@process.register(list)
def _(value):
    return f"List of {len(value)} items"

print("\n@singledispatch (function overloading):")
print(f"  process(42) = {process(42)}")
print(f"  process('hello') = {process('hello')}")
print(f"  process([1,2,3]) = {process([1,2,3])}")

# ============================================================
# 6. STACKING DECORATORS — order matters!
# ============================================================
def bold(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return f"<b>{func(*args, **kwargs)}</b>"
    return wrapper

def italic(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return f"<i>{func(*args, **kwargs)}</i>"
    return wrapper

@bold
@italic
def greeting(name):
    return f"Hello, {name}!"

print("\nStacked decorators:")
print(f"  {greeting('World')}")
# Order: bold(italic(greeting)) => <b><i>Hello, World!</i></b>

# ============================================================
# 7. DECORATOR WITH CLASS — keeping state
# ============================================================
class Cache:
    def __init__(self, func):
        functools.update_wrapper(self, func)
        self.func = func
        self.cache = {}

    def __call__(self, *args):
        if args not in self.cache:
            print(f"  Cache miss for {args}")
            self.cache[args] = self.func(*args)
        else:
            print(f"  Cache hit for {args}")
        return self.cache[args]

@Cache
def expensive_calc(n):
    print(f"  Computing {n}...")
    return sum(i * i for i in range(n))

print("\nStateful class decorator:")
print(f"  Result: {expensive_calc(1000)}")
print(f"  Result: {expensive_calc(1000)}")  # Cached!
print(f"  Result: {expensive_calc(500)}")

# ============================================================
# 8. METACLASSES — class of a class (the deepest magic)
# ============================================================
# In JS: You can't really do this. Python classes are objects.

class SingletonMeta(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]

class Database(metaclass=SingletonMeta):
    def __init__(self):
        self.connection = "Connected!"

db1 = Database()
db2 = Database()
print(f"\nSingleton metaclass:")
print(f"  Same instance? {db1 is db2}")  # True!

# ============================================================
# 9. __getattr__ and __getattribute__ — dynamic attribute access
# ============================================================
class DynamicConfig:
    def __init__(self, **kwargs):
        self.__dict__.update(kwargs)

    def __getattr__(self, name):
        """Called when normal attribute lookup fails"""
        return f"'{name}' not configured"

    def __setattr__(self, name, value):
        """Called for every attribute assignment"""
        print(f"  Setting {name} = {value}")
        super().__setattr__(name, value)

print("\nDynamic attribute access:")
config = DynamicConfig(host="localhost")
config.port = 8080  # Triggers __setattr__
print(f"  host: {config.host}")
print(f"  port: {config.port}")
print(f"  debug: {config.debug}")  # Triggers __getattr__

# ============================================================
if __name__ == "__main__":
    print("\n✅ All decorator examples done!")
