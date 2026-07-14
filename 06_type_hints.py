"""
Type Hints & Static Typing
--------------------------
Python's gradual typing system. Like TypeScript but built into Python.
Run: python 06_type_hints.py
"""

from typing import (
    List, Dict, Tuple, Set, Optional, Union, Any, Callable,
    TypeVar, Generic, Literal, Protocol, TypedDict, TypeAlias,
    Annotated, overload
)
from dataclasses import dataclass

# ============================================================
# 1. BASIC TYPE HINTS — like TypeScript annotations
# ============================================================
# JS/TS: function greet(name: string): string { }

def greet(name: str) -> str:
    return f"Hello, {name}!"

def add(a: int, b: int) -> int:
    return a + b

# Python won't enforce these at runtime! They're just hints.
print(greet(42))  # Works! No runtime error (but linters will complain)
print(add("a", "b"))  # Also works at runtime!

# ============================================================
# 2. COMPLEX TYPES
# ============================================================

# Collections (use lowercase in Python 3.9+)
def process_items(items: list[str]) -> dict[str, int]:
    return {item: len(item) for item in items}

# Before Python 3.9, you needed typing imports:
def process_items_typed(items: List[str]) -> Dict[str, int]:
    return {item: len(item) for item in items}

# Optional = Union[X, None] = X | None
def find_user(user_id: int) -> Optional[str]:
    if user_id == 1:
        return "Alice"
    return None  # Explicitly returning None

# Python 3.10+ syntax:
def find_user_modern(user_id: int) -> str | None:
    if user_id == 1:
        return "Alice"
    return None

# Union — can be multiple types
def double(value: Union[int, float]) -> Union[int, float]:
    return value * 2

# Python 3.10+ syntax:
def double_modern(value: int | float) -> int | float:
    return value * 2

# Tuple with fixed types (like a struct)
def get_position() -> tuple[float, float, float]:
    return (1.0, 2.0, 3.0)

# ============================================================
# 3. TypeVar & Generics — like TypeScript generics
# ============================================================
# TS: function first<T>(arr: T[]): T | undefined

T = TypeVar("T")
K = TypeVar("K")
V = TypeVar("V")

def first(items: list[T]) -> T:
    return items[0]

def get_first_key(mapping: dict[K, V]) -> K:
    return next(iter(mapping))

# Usage
result: str = first(["a", "b", "c"])  # T is str
num: int = first([1, 2, 3])  # T is int
key: str = get_first_key({"x": 1, "y": 2})  # K is str

print(f"first(['a','b','c']) = {result}")
print(f"first([1,2,3]) = {num}")
print(f"get_first_key({{'x':1}}) = {key}")

# ============================================================
# 4. Generic Classes — like TypeScript generic interfaces
# ============================================================
class Stack(Generic[T]):
    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        return self._items.pop()

    def peek(self) -> T:
        return self._items[-1]

    def is_empty(self) -> bool:
        return len(self._items) == 0

# Typed stacks
int_stack: Stack[int] = Stack()
int_stack.push(1)
int_stack.push(2)
print(f"\nGeneric stack pop: {int_stack.pop()}")

str_stack: Stack[str] = Stack()
str_stack.push("hello")
print(f"Generic stack peek: {str_stack.peek()}")

# ============================================================
# 5. TypedDict — typed dictionaries
# ============================================================
# Like TypeScript's interface for objects

class UserDict(TypedDict):
    name: str
    age: int
    email: str

class ConfigDict(TypedDict, total=False):  # total=False = all optional
    host: str
    port: int
    debug: bool

def process_user(user: UserDict) -> str:
    return f"{user['name']} ({user['age']})"

user: UserDict = {"name": "Alice", "age": 30, "email": "alice@example.com"}
print(f"\nTypedDict: {process_user(user)}")

# ============================================================
# 6. Literal — restrict to specific values
# ============================================================
# TS: type Direction = "up" | "down" | "left" | "right"

Direction = Literal["up", "down", "left", "right"]

def move(direction: Direction, steps: int) -> str:
    return f"Moving {direction} {steps} steps"

print(f"\nLiteral type: {move('up', 5)}")

# ============================================================
# 7. Annotated — metadata on types (Python 3.9+)
# ============================================================
# TS: No direct equivalent

def greet_user(
    name: Annotated[str, "The user's name"],
    age: Annotated[int, "Must be positive"]
) -> str:
    return f"{name}, {age}"

print(f"\nAnnotated: {greet_user('Alice', 30)}")

# ============================================================
# 8. Callable — function types
# ============================================================
# TS: (x: number) => number

def apply_twice(func: Callable[[int], int], value: int) -> int:
    return func(func(value))

def double(x: int) -> int:
    return x * 2

def add_one(x: int) -> int:
    return x + 1

print(f"\nCallable: {apply_twice(double, 3)}")  # 3 -> 6 -> 12
print(f"Callable: {apply_twice(add_one, 3)}")   # 3 -> 4 -> 5

# ============================================================
# 9. Protocol — structural subtyping (like TypeScript interfaces)
# ============================================================
# TS: interface Printable { toString(): string }

class Printable(Protocol):
    def __str__(self) -> str: ...

class SupportsLessThan(Protocol):
    def __lt__(self, other: "SupportsLessThan") -> bool: ...

def print_item(item: Printable) -> None:
    print(f"  Printable: {item}")

class MyData:
    def __init__(self, value: int):
        self.value = value

    def __str__(self) -> str:
        return f"MyData({self.value})"

# MyData doesn't explicitly inherit from Printable,
# but it implements the protocol, so it works!
print("\nProtocol (structural typing):")
print_item(MyData(42))

# ============================================================
# 10. overload — multiple signatures for same function
# ============================================================
@overload
def process(value: int) -> int: ...
@overload
def process(value: str) -> str: ...

def process(value: int | str) -> int | str:
    if isinstance(value, int):
        return value * 2
    return value.upper()

print(f"\nOverload: {process(5)}")
print(f"Overload: {process('hello')}")

# ============================================================
# 11. TYPE ALIASES — make complex types readable
# ============================================================
Vector: TypeAlias = list[float]
Matrix: TypeAlias = list[Vector]
JSON: TypeAlias = dict[str, Any]

def dot_product(a: Vector, b: Vector) -> float:
    return sum(x * y for x, y in zip(a, b))

print(f"\nType aliases: {dot_product([1, 2, 3], [4, 5, 6])}")

# ============================================================
if __name__ == "__main__":
    print("\n✅ All type hint examples done!")
    print("   Tip: Run 'mypy 06_type_hints.py' to check types statically!")
