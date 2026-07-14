"""
Truly Advanced Python
---------------------
The deep stuff that separates experts from intermediates.
Run: python 11_truly_advanced.py
"""

import sys
import ast
import inspect
import importlib
import weakref
import types
from functools import cached_property
from typing import NamedTuple

# ============================================================
# 1. __new__ vs __init__ — object creation protocol
# ============================================================
# __new__ creates the instance (can return a DIFFERENT object)
# __init__ initializes it (cannot return anything)

class Singleton:
    """Only one instance ever exists"""
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        self.id = id(self)  # Only runs ONCE

s1 = Singleton()
s2 = Singleton()
print("__new__ vs __init__:")
print(f"  Same object? {s1 is s2}")  # True
print(f"  s1.id={s1.id}, s2.id={s2.id}")

# Immutable type creation — __new__ is the ONLY way
class FrozenPoint(NamedTuple):
    x: float
    y: float
    # __new__ handles creation, __init__ isn't needed

# ============================================================
# 2. DATA MODEL — operator overloading via magic methods
# ============================================================
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Arithmetic
    def __add__(self, other):       # v1 + v2
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, scalar):      # v * 2
        return Vector(self.x * scalar, self.y * scalar)

    def __rmul__(self, scalar):     # 2 * v (reflected)
        return self.__mul__(scalar)

    # Comparison
    def __eq__(self, other):        # v1 == v2
        return self.x == other.x and self.y == other.y

    def __lt__(self, other):        # v1 < v2
        return abs(self) < abs(other)

    # Container protocol
    def __getitem__(self, index):   # v[0]
        return (self.x, self.y)[index]

    def __len__(self):              # len(v)
        return 2

    def __contains__(self, value):  # 3 in v
        return value in (self.x, self.y)

    # String representations
    def __repr__(self):             # repr(v)
        return f"Vector({self.x}, {self.y})"

    def __str__(self):              # str(v)
        return f"({self.x}, {self.y})"

    def __format__(self, spec):     # f"{v:.2f}"
        if spec == "mag":
            return f"|{self}|={abs(self):.2f}"
        return f"({self.x:.{spec}f}, {self.y:.{spec}f})"

    # Unary operators
    def __neg__(self):              # -v
        return Vector(-self.x, -self.y)

    def __abs__(self):              # abs(v)
        return (self.x ** 2 + self.y ** 2) ** 0.5

    # Hashing (for sets/dicts)
    def __hash__(self):
        return hash((self.x, self.y))

    # Boolean
    def __bool__(self):             # if v:
        return abs(self) > 0

print("\nData model (operator overloading):")
v1 = Vector(3, 4)
v2 = Vector(1, 2)
print(f"  v1 + v2 = {v1 + v2}")
print(f"  v1 * 3 = {v1 * 3}")
print(f"  3 * v1 = {3 * v1}")
print(f"  v1[0] = {v1[0]}")
print(f"  len(v1) = {len(v1)}")
print(f"  3 in v1 = {3 in v1}")
print(f"  -v1 = {-v1}")
print(f"  abs(v1) = {abs(v1)}")
print(f"  repr: {repr(v1)}")
print(f"  format .2f: {v1:.2f}")
print(f"  format mag: {v1:mag}")
print(f"  bool(Vector(0,0)) = {bool(Vector(0, 0))}")

# ============================================================
# 3. WALRUS OPERATOR := — assignment expressions (3.8+)
# ============================================================
print("\nWalrus operator (:=):")

# In conditionals
data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Without walrus (calls function twice or needs temp var)
filtered = [x for x in data if x % 2 == 0]

# With walrus — assign AND use in same expression
results = []
for x in data:
    if (y := x ** 2) > 25:
        results.append(y)
print(f"  Walrus in loop: {results}")

# In while
import random
random.seed(42)
while (value := random.randint(1, 10)) != 7:
    pass
print(f"  Walrus in while: found {value}")

# In f-strings
name = "Python"
print(f"  {name = }")  # prints: name = 'Python'

# ============================================================
# 4. EXCEPTION GROUPS — multiple exceptions (3.11+)
# ============================================================
print("\nException groups (3.11+):")

def validate_user(data):
    errors = []
    if not data.get("name"):
        errors.append(ValueError("Name required"))
    if not data.get("email"):
        errors.append(ValueError("Email required"))
    if data.get("age", 0) < 0:
        errors.append(ValueError("Age must be positive"))
    if errors:
        raise ExceptionGroup("Validation failed", errors)

try:
    validate_user({})
except* ValueError as eg:
    print(f"  Caught {len(eg.exceptions)} validation errors:")
    for err in eg.exceptions:
        print(f"    - {err}")

# ============================================================
# 5. ADVANCED PATTERN MATCHING — guards, captures, sequences (3.10+)
# ============================================================
print("\nAdvanced pattern matching:")

def process_event(event):
    match event:
        case {"type": "click", "x": x, "y": y} if x > 100:
            return f"Click at ({x}, {y}) in active zone"
        case {"type": "click", "x": x, "y": y}:
            return f"Click at ({x}, {y}) in inactive zone"
        case {"type": "keypress", "key": str(key) if len(key) == 1}:
            return f"Key press: '{key}'"
        case {"type": "keypress", "key": str(key)}:
            return f"Special key: {key}"
        case [first, *rest]:
            return f"Sequence starting with {first}, {len(rest)} more"
        case _:
            return f"Unknown: {event}"

events = [
    {"type": "click", "x": 150, "y": 200},
    {"type": "click", "x": 50, "y": 100},
    {"type": "keypress", "key": "a"},
    {"type": "keypress", "key": "Enter"},
    [1, 2, 3, 4],
]
for event in events:
    print(f"  {process_event(event)}")

# ============================================================
# 6. functools.cached_property — lazy computed property (3.8+)
# ============================================================
import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    @cached_property
    def area(self):
        """Computed once, then cached on the instance"""
        print(f"  Computing area for r={self.radius}...")
        return math.pi * self.radius ** 2

    @cached_property
    def circumference(self):
        print(f"  Computing circumference for r={self.radius}...")
        return 2 * math.pi * self.radius

print("\ncached_property:")
c = Circle(5)
print(f"  First access: {c.area}")
print(f"  Second access: {c.area}")  # No computation!
print(f"  Circumference: {c.circumference}")

# ============================================================
# 7. weakref — references that don't prevent garbage collection
# ============================================================
print("\nweakref:")

class ExpensiveObject:
    def __init__(self, name):
        self.name = name
        print(f"  Created {name}")

    def __del__(self):
        print(f"  Destroyed {self.name}")

# Normal reference keeps object alive
obj = ExpensiveObject("KeepAlive")
strong_ref = obj
del obj
print("  After del obj: still alive (strong_ref holds it)")
del strong_ref
# Object destroyed here

# Weak reference doesn't prevent GC
obj = ExpensiveObject("WeakOne")
weak = weakref.ref(obj)
print(f"  weak() is obj: {weak() is obj}")  # True
del obj
print(f"  After del, weak() is None: {weak() is None}")  # True

# WeakValueDictionary — auto-cleans when values are GC'd
cache = weakref.WeakValueDictionary()
obj = ExpensiveObject("Cached")
cache["key"] = obj
print(f"  In cache? {'key' in cache}")
del obj
print(f"  After del, in cache? {'key' in cache}")  # False!

# ============================================================
# 8. __init_subclass__ — class registration without metaclasses
# ============================================================
print("\n__init_subclass__:")

class Plugin:
    _registry: dict[str, type] = {}

    def __init_subclass__(cls, plugin_name: str = "", **kwargs):
        super().__init_subclass__(**kwargs)
        if plugin_name:
            Plugin._registry[plugin_name] = cls

class AuthPlugin(Plugin, plugin_name="auth"):
    pass

class CachePlugin(Plugin, plugin_name="cache"):
    pass

class NoNamePlugin(Plugin):  # No name = not registered
    pass

print(f"  Registry: {list(Plugin._registry.keys())}")
print(f"  Lookup: {Plugin._registry['auth']}")

# ============================================================
# 9. __set_name__ — descriptors that know their attribute name
# ============================================================
print("\n__set_name__ (auto-naming descriptors):")

class Field:
    def __init__(self, field_type="str"):
        self.field_type = field_type

    def __set_name__(self, owner, name):
        self.name = name
        self.storage = f"_{name}"

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, self.storage, None)

    def __set__(self, obj, value):
        print(f"    Setting {self.name} = {value!r}")
        setattr(obj, self.storage, value)

class UserForm:
    username = Field()
    email = Field()
    age = Field("int")

    def __init__(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)

form = UserForm(username="alice", email="alice@example.com", age=30)
print(f"  username: {form.username}")
print(f"  email: {form.email}")

# ============================================================
# 10. __class_getitem__ — generic syntax for your own classes
# ============================================================
print("\n__class_getitem__ (custom generic types):")

class TypedBox:
    _type = object

    def __class_getitem__(cls, item):
        return type(f"TypedBox[{item.__name__}]", (cls,), {"_type": item})

    def __init__(self, value):
        if not isinstance(value, self._type):
            raise TypeError(f"Expected {self._type}, got {type(value)}")
        self.value = value

IntBox = TypedBox[int]
StrBox = TypedBox[str]

box = IntBox(42)
print(f"  TypedBox[int](42) = {box.value}")

try:
    StrBox(42)
except TypeError as e:
    print(f"  Type check works: {e}")

# ============================================================
# 11. importlib — dynamic imports
# ============================================================
print("\nimportlib (dynamic imports):")

# Import by string name
math_mod = importlib.import_module("math")
print(f"  pi from dynamic import: {math_mod.pi:.4f}")

# Import with from_list
os_path = importlib.import_module("os.path")
print(f"  isfile: {os_path.isfile(__file__)}")

# ============================================================
# 12. ast module — parse and analyze code
# ============================================================
print("\nast module (code analysis):")

code = """
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)
"""

tree = ast.parse(code)
for node in ast.walk(tree):
    if isinstance(node, ast.FunctionDef):
        print(f"  Function: {node.name} (line {node.lineno})")
    elif isinstance(node, ast.Return):
        print(f"    Return statement found")

# ============================================================
# 13. inspect module — runtime introspection
# ============================================================
print("\ninspect module (introspection):")

def complex_func(a: int, b: str = "hello") -> bool:
    """A complex function with type hints."""
    return True

sig = inspect.signature(complex_func)
print(f"  Signature: {sig}")
for name, param in sig.parameters.items():
    print(f"    {name}: {param.annotation} = {param.default}")

print(f"  Source file: {inspect.getfile(complex_func)}")
print(f"  Is coroutine? {inspect.iscoroutinefunction(complex_func)}")

# ============================================================
# 14. __format__ — custom formatting
# ============================================================
print("\n__format__ (custom formatting):")

class Money:
    def __init__(self, amount, currency="USD"):
        self.amount = amount
        self.currency = currency

    def __format__(self, spec):
        if spec == "":
            return f"${self.amount:.2f}"
        if spec == "eur":
            return f"€{self.amount:.2f}"
        if spec == "compact":
            return f"{self.currency}{self.amount:,.0f}"
        return format(self.amount, spec)

price = Money(1234.56)
print(f"  Default: {price}")
print(f"  EUR: {price:eur}")
print(f"  Compact: {price:compact}")
print(f"  Precision: {price:.0f}")

# ============================================================
# 15. contextlib.contextmanager — advanced patterns
# ============================================================
print("\ncontextlib advanced:")

from contextlib import contextmanager, ExitStack, closing

# Yielding a value with error handling
@contextmanager
def managed_resource(name):
    print(f"  Acquiring {name}")
    resource = {"name": name, "active": True}
    try:
        yield resource
    except Exception as e:
        resource["active"] = False
        print(f"  Error with {name}: {e}")
        raise
    finally:
        resource["active"] = False
        print(f"  Releasing {name}")

with managed_resource("DB") as res:
    print(f"  Using {res['name']}")
# Cleanup happens automatically

# ============================================================
if __name__ == "__main__":
    print("\n✅ All truly advanced examples done!")
