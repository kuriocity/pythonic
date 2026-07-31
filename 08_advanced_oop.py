"""
Advanced OOP Concepts
---------------------
Python's OOP goes deeper than JavaScript's.
Run: python 08_advanced_oop.py
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import ClassVar

# ============================================================
# 1. ABSTRACT BASE CLASSES — interfaces with enforcement
# ============================================================
# JS: No enforcement, just convention. Python actually prevents instantiation.

class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        """Subclasses MUST implement this"""
        pass

    @abstractmethod
    def perimeter(self) -> float:
        pass

    def describe(self) -> str:
        """Concrete method — inherited as-is"""
        return f"{self.__class__.__name__}: area={self.area():.2f}"

class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def area(self) -> float:
        return 3.14159 * self.radius ** 2

    def perimeter(self) -> float:
        return 2 * 3.14159 * self.radius

class Rectangle(Shape):
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)

print("Abstract Base Classes:")
shapes: list[Shape] = [Circle(5), Rectangle(4, 6)]
for shape in shapes:
    print(f"  {shape.describe()}")

# shape = Shape()  # TypeError: Can't instantiate abstract class!

# ============================================================
# 2. DATACLASS FIELDS — advanced defaults
# ============================================================
@dataclass
class Player:
    name: str
    level: int = 1
    inventory: list[str] = field(default_factory=list)  # Mutable default!
    stats: dict[str, int] = field(default_factory=lambda: {"hp": 100, "mp": 50})
    _private: str = field(default="hidden", repr=False, compare=False)

    def level_up(self):
        self.level += 1
        self.stats["hp"] += 10

print("\nAdvanced dataclass:")
p = Player("Alice")
print(f"  {p}")
p.level_up()
print(f"  After level up: {p}")

# Post-init processing
@dataclass
class User:
    first_name: str
    last_name: str
    full_name: str = field(init=False)  # Computed in __post_init__

    def __post_init__(self):
        self.full_name = f"{self.first_name} {self.last_name}"

user = User("John", "Doe")
print(f"  User full name: {user.full_name}")

# ============================================================
# 3. __slots__ — memory-efficient classes
# ============================================================
# JS: No equivalent. Python objects normally use a __dict__ (hashmap).
# __slots__ tells Python exactly which attributes exist → less memory

class PointSlots:
    __slots__ = ('x', 'y')  # No __dict__!

    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

class PointDict:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

# Memory comparison
import sys
p_slots = PointSlots(1, 2)
p_dict = PointDict(1, 2)

print(f"\n__slots__ memory:")
print(f"  With slots: {sys.getsizeof(p_slots) + sys.getsizeof(p_slots.__dict__) if hasattr(p_slots, '__dict__') else sys.getsizeof(p_slots)} bytes")
print(f"  Without slots: {sys.getsizeof(p_dict) + sys.getsizeof(p_dict.__dict__)} bytes")
print(f"  Has __dict__? slots={hasattr(p_slots, '__dict__')}, dict={hasattr(p_dict, '__dict__')}")

# ============================================================
# 4. DESCRIPTORS — managed attributes (the mechanism behind @property)
# ============================================================
class Validated:
    """Descriptor that validates values on set"""
    def __init__(self, min_value=None, max_value=None):
        self.min_value = min_value
        self.max_value = max_value

    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, f"_{self.name}", None)

    def __set__(self, obj, value):
        if self.min_value is not None and value < self.min_value:
            raise ValueError(f"{self.name} must be >= {self.min_value}")
        if self.max_value is not None and value > self.max_value:
            raise ValueError(f"{self.name} must be <= {self.max_value}")
        setattr(obj, f"_{self.name}", value)

class Student:
    age = Validated(min_value=0, max_value=150)
    grade = Validated(min_value=0, max_value=100)

    def __init__(self, name: str, age: int, grade: int):
        self.name = name
        self.age = age  # Triggers descriptor __set__
        self.grade = grade

print("\nDescriptors:")
s = Student("Alice", 20, 95)
print(f"  {s.name}: age={s.age}, grade={s.grade}")

try:
    s.age = -5  # Raises ValueError!
except ValueError as e:
    print(f"  Validation works: {e}")

# ============================================================
# 5. MIXINS — multiple inheritance for behavior
# ============================================================
class JsonMixin:
    """Adds JSON serialization to any class"""
    def to_json(self) -> str:
        import json
        return json.dumps(self.__dict__, indent=2)

    @classmethod
    def from_json(cls, json_str: str):
        import json
        data = json.loads(json_str)
        return cls(**data)

class LogMixin:
    """Adds logging to any class"""
    def log(self, message: str):
        print(f"  [{self.__class__.__name__}] {message}")

class Employee(JsonMixin, LogMixin):
    def __init__(self, name: str, salary: float):
        self.name = name
        self.salary = salary

print("\nMixins:")
emp = Employee("Alice", 75000)
emp.log(f"Created employee: {emp.name}")
json_str = emp.to_json()
print(f"  JSON: {json_str}")

# ============================================================
# 6. ENUMS — named constants
# ============================================================
from enum import Enum, auto

class Direction(Enum):
    UP = auto()     # auto() assigns next integer
    DOWN = auto()
    LEFT = auto()
    RIGHT = auto()

class Color(Enum):
    RED = "#FF0000"
    GREEN = "#00FF00"
    BLUE = "#0000FF"

print("\nEnums:")
print(f"  Direction.UP = {Direction.UP}")
print(f"  Direction.UP.value = {Direction.UP.value}")
print(f"  Color.RED.name = {Color.RED.name}")

# Compare by identity, not value
print(f"  Direction.UP is Direction.UP: {Direction.UP is Direction.UP}")
print(f"  Direction.UP == Direction.DOWN: {Direction.UP == Direction.DOWN}")

# Iterate
for d in Direction:
    print(f"  {d.name} = {d.value}")

# ============================================================
# 7. __call__ — making instances callable
# ============================================================
class Multiplier:
    def __init__(self, factor: float):
        self.factor = factor

    def __call__(self, x: float) -> float:
        return x * self.factor

double = Multiplier(2)
triple = Multiplier(3)

print(f"\nCallable class:")
print(f"  double(5) = {double(5)}")
print(f"  triple(5) = {triple(5)}")
print(f"  callable? {callable(double)}")

# ============================================================
# 8. __slots__ + __init_subclass__ — class configuration
# ============================================================
class Plugin:
    registry: ClassVar[list[type]] = []

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        Plugin.registry.append(cls)

class AuthPlugin(Plugin):
    pass

class CachePlugin(Plugin):
    pass

print(f"\n__init_subclass__ registry:")
print(f"  Registered plugins: {[p.__name__ for p in Plugin.registry]}")

# ============================================================
# 9. __hash__ and __eq__ — custom equality
# ============================================================
@dataclass(frozen=True, eq=True)
class Point:
    x: float
    y: float
    # frozen=True makes it hashable automatically!

# Works in sets and as dict keys
points = {Point(1, 2), Point(3, 4), Point(1, 2)}  # Duplicate removed!
print(f"\nHashable dataclass:")
print(f"  Unique points: {points}")
print(f"  Point(1,2) in set? {Point(1, 2) in points}")

# ============================================================
if __name__ == "__main__":
    print("\n✅ All advanced OOP examples done!")
