"""
Context Managers
----------------
The 'with' statement — Python's answer to resource management.
Run: python 05_context_managers.py
"""

from contextlib import contextmanager, suppress, redirect_stdout, ExitStack
from io import StringIO
import time
import os

# ============================================================
# 1. BASIC CONTEXT MANAGER — __enter__ and __exit__
# ============================================================
# JS: try/finally, but Python's with-statement is more elegant

class Timer:
    """Times a block of code"""
    def __enter__(self):
        self.start = time.perf_counter()
        return self  # Value assigned to 'as' variable

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.elapsed = time.perf_counter() - self.start
        print(f"  Elapsed: {self.elapsed:.4f}s")
        # Return False to propagate exceptions, True to suppress
        return False

print("Basic context manager:")
with Timer() as t:
    time.sleep(0.1)
print(f"  Stored elapsed: {t.elapsed:.4f}s")

# ============================================================
# 2. @contextmanager decorator — generator-based (EASIER)
# ============================================================
# This is the Pythonic way — no class needed for simple cases

@contextmanager
def managed_file(filename, mode):
    """Opens a file and ensures it's closed"""
    f = open(filename, mode)
    try:
        yield f  # This is the 'with' block
    finally:
        f.close()  # Always runs, even on exception

print("\n@contextmanager:")
with managed_file("test_context.txt", "w") as f:
    f.write("Hello from context manager!")
    print(f"  File open, writing...")

# Verify file is closed
# f.write("test")  # Would fail! File is closed

# ============================================================
# 3. DATABASE CONNECTION EXAMPLE
# ============================================================
class DatabaseConnection:
    """Simulates a database connection with proper cleanup"""
    def __init__(self, db_name):
        self.db_name = db_name
        self.connected = False

    def __enter__(self):
        print(f"  Opening connection to {self.db_name}")
        self.connected = True
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"  Closing connection to {self.db_name}")
        self.connected = False
        if exc_type is not None:
            print(f"  Exception occurred: {exc_val}")
        return False  # Don't suppress exceptions

    def query(self, sql):
        if not self.connected:
            raise RuntimeError("Not connected!")
        print(f"  Executing: {sql}")
        return [{"id": 1, "name": "Alice"}]

print("\nDatabase context manager:")
with DatabaseConnection("mydb") as db:
    result = db.query("SELECT * FROM users")
    print(f"  Result: {result}")

# ============================================================
# 4. suppress — context manager to ignore exceptions
# ============================================================
# JS: try/catch with empty catch block (but this is cleaner)

print("\nsuppress:")
with suppress(FileNotFoundError):
    os.remove("this_file_does_not_exist.txt")
    print("  This won't print")
print("  Execution continues normally!")

# Compare to try/except:
try:
    os.remove("this_file_does_not_exist.txt")
except FileNotFoundError:
    pass  # Ugly

# ============================================================
# 5. redirect_stdout — capture print output
# ============================================================
print("\nredirect_stdout:")
f = StringIO()
with redirect_stdout(f):
    print("This goes to the string buffer")
    print("Not to the console")

output = f.getvalue()
print(f"  Captured: {output.strip()}")

# ============================================================
# 6. ExitStack — dynamically manage multiple context managers
# ============================================================
# JS: Nothing like this — you'd need nested try/finally blocks

@contextmanager
def tag(name):
    print(f"<{name}>", end="")
    yield
    print(f"</{name}>", end="")

print("\nExitStack:")
with ExitStack() as stack:
    # Dynamically enter multiple context managers
    stack.enter_context(tag("div"))
    stack.enter_context(tag("p"))
    print("Hello, World!", end="")
# Automatically exits all in LIFO order: </p></div>

# ============================================================
# 7. CONTEXT MANAGER FOR STATE MANAGEMENT
# ============================================================
class AtomicTransaction:
    """Simulates a transaction that can be committed or rolled back"""
    def __init__(self, data_store):
        self.data_store = data_store
        self.changes = []

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            # No exception — commit
            for key, value in self.changes:
                self.data_store[key] = value
            print(f"  Committed {len(self.changes)} changes")
        else:
            # Exception — rollback
            self.changes.clear()
            print(f"  Rolled back due to: {exc_val}")
        return False

    def set(self, key, value):
        self.changes.append((key, value))

print("\nTransaction context manager:")
store = {}
try:
    with AtomicTransaction(store) as tx:
        tx.set("name", "Alice")
        tx.set("age", 30)
        print("  Transaction in progress...")
        # raise ValueError("Oops!")  # Uncomment to test rollback
except ValueError:
    pass
print(f"  Store: {store}")

# ============================================================
# 8. NESTED CONTEXT MANAGERS — comma syntax
# ============================================================
print("\nNested context managers (comma syntax):")
with Timer() as t1, managed_file("test_nested.txt", "w") as f:
    f.write("Nested works!")
    time.sleep(0.05)

# Python 3.10+ allows parentheses:
# with (
#     Timer() as t1,
#     managed_file("test.txt", "w") as f,
# ):
#     pass

# ============================================================
# 9. ASYNC CONTEXT MANAGERS (bonus — for asyncio)
# ============================================================
# These use __aenter__ and __aexit__
# async with aiohttp.ClientSession() as session:
#     async with session.get(url) as resp:
#         data = await resp.json()

# ============================================================
if __name__ == "__main__":
    # Cleanup
    for f in ["test_context.txt", "test_nested.txt"]:
        if os.path.exists(f):
            os.remove(f)
    print("\n✅ All context manager examples done!")
