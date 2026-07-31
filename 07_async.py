"""
Async Programming
-----------------
asyncio — Python's answer to Node.js's event loop.
Run: python 07_async.py
"""

import asyncio
import time
from typing import Coroutine, Any

# ============================================================
# 1. BASICS — async/await (just like JS!)
# ============================================================
# JS: async function fetchData() { await fetch(url) }
# Python: async def fetch_data(): await aiohttp.get(url)

async def say_hello():
    print("  Hello")
    await asyncio.sleep(1)  # Like setTimeout/Promise
    print("  World")

print("Basic async/await:")
# In Node: await say_hello() works at top level
# In Python, you need asyncio.run()
asyncio.run(say_hello())

# ============================================================
# 2. CONCURRENT EXECUTION — gather (like Promise.all)
# ============================================================
async def fetch_data(url: str, delay: float) -> dict:
    """Simulates an async HTTP request"""
    print(f"  Starting fetch from {url}")
    await asyncio.sleep(delay)  # Simulate network delay
    print(f"  Finished fetch from {url}")
    return {"url": url, "data": f"Response from {url}"}

async def concurrent_fetch():
    print("\nConcurrent fetch (like Promise.all):")
    start = time.perf_counter()

    # These run CONCURRENTLY, not sequentially!
    results = await asyncio.gather(
        fetch_data("api.example.com/users", 1.0),
        fetch_data("api.example.com/posts", 1.5),
        fetch_data("api.example.com/comments", 0.8),
    )

    elapsed = time.perf_counter() - start
    print(f"  All done in {elapsed:.1f}s (not {1.0 + 1.5 + 0.8:.1f}s!)")
    for r in results:
        print(f"  Got: {r['data']}")

asyncio.run(concurrent_fetch())

# ============================================================
# 3. TASKS — fire and forget, or cancel
# ============================================================
async def background_task(name: str, delay: float):
    print(f"  [{name}] Starting background work")
    await asyncio.sleep(delay)
    print(f"  [{name}] Completed!")
    return f"{name} result"

async def task_management():
    print("\nTask management:")

    # Create tasks — they start immediately
    task1 = asyncio.create_task(background_task("A", 2.0))
    task2 = asyncio.create_task(background_task("B", 1.0))

    # Do other work while tasks run
    print("  Main thread doing other work...")
    await asyncio.sleep(0.5)

    # Check if tasks are done
    print(f"  Task B done? {task2.done()}")
    print(f"  Task A done? {task1.done()}")

    # Wait for them
    result2 = await task2
    result1 = await task1
    print(f"  Results: {result1}, {result2}")

asyncio.run(task_management())

# ============================================================
# 4. WAIT — more control than gather
# ============================================================
async def slow_task(name: str, delay: float):
    await asyncio.sleep(delay)
    return f"{name} done"

async def wait_example():
    print("\nasyncio.wait (with timeout):")
    tasks = [
        asyncio.create_task(slow_task("Fast", 0.5)),
        asyncio.create_task(slow_task("Medium", 1.0)),
        asyncio.create_task(slow_task("Slow", 5.0)),
    ]

    # Wait with timeout
    done, pending = await asyncio.wait(tasks, timeout=1.5)

    print(f"  Completed: {[t.result() for t in done]}")
    print(f"  Still pending: {len(pending)} tasks")

    # Cancel pending
    for task in pending:
        task.cancel()

asyncio.run(wait_example())

# ============================================================
# 5. ASYNC GENERATORS — async iteration
# ============================================================
async def async_range(n: int):
    """Async generator — like async iteration in JS"""
    for i in range(n):
        await asyncio.sleep(0.1)
        yield i

async def async_generator_example():
    print("\nAsync generator:")
    async for num in async_range(5):
        print(f"  Got: {num}")

asyncio.run(async_generator_example())

# ============================================================
# 6. ASYNC CONTEXT MANAGERS
# ============================================================
class AsyncDatabase:
    async def __aenter__(self):
        print("  Opening async DB connection")
        await asyncio.sleep(0.1)
        return self

    async def __aexit__(self, *args):
        print("  Closing async DB connection")
        await asyncio.sleep(0.1)

    async def query(self, sql: str):
        await asyncio.sleep(0.1)
        return f"Result of: {sql}"

async def async_context_example():
    print("\nAsync context manager:")
    async with AsyncDatabase() as db:
        result = await db.query("SELECT 1")
        print(f"  {result}")

asyncio.run(async_context_example())

# ============================================================
# 7. SEMAPHORE — limit concurrency
# ============================================================
# JS: p-limit or similar library needed

semaphore = asyncio.Semaphore(3)  # Max 3 concurrent

async def limited_task(n: int):
    async with semaphore:
        print(f"  Task {n} started (max 3 concurrent)")
        await asyncio.sleep(1)
        print(f"  Task {n} finished")

async def semaphore_example():
    print("\nSemaphore (limit concurrency):")
    # Create 10 tasks but only 3 run at a time
    tasks = [limited_task(i) for i in range(10)]
    await asyncio.gather(*tasks)

asyncio.run(semaphore_example())

# ============================================================
# 8. QUEUE — producer/consumer pattern
# ============================================================
async def producer(queue: asyncio.Queue, n: int):
    for i in range(n):
        await asyncio.sleep(0.2)
        await queue.put(f"item_{i}")
        print(f"  Produced: item_{i}")
    await queue.put(None)  # Sentinel

async def consumer(queue: asyncio.Queue, name: str):
    while True:
        item = await queue.get()
        if item is None:
            await queue.put(None)  # Signal other consumers
            break
        print(f"  [{name}] Consumed: {item}")
        await asyncio.sleep(0.3)  # Processing time
        queue.task_done()

async def queue_example():
    print("\nProducer/Consumer queue:")
    queue = asyncio.Queue(maxsize=5)

    await asyncio.gather(
        producer(queue, 8),
        consumer(queue, "Worker-1"),
        consumer(queue, "Worker-2"),
    )

asyncio.run(queue_example())

# ============================================================
# 9. RUN_IN_EXECUTOR — bridge to synchronous code
# ============================================================
import concurrent.futures

def cpu_intensive_task(n: int) -> int:
    """Blocking/synchronous function"""
    return sum(i * i for i in range(n))

async def bridge_to_sync():
    print("\nrun_in_executor (bridge sync/async):")
    loop = asyncio.get_event_loop()

    # Run blocking code in thread pool without blocking event loop
    with concurrent.futures.ThreadPoolExecutor() as pool:
        result = await loop.run_in_executor(pool, cpu_intensive_task, 1_000_000)
        print(f"  CPU result: {result}")

asyncio.run(bridge_to_sync())

# ============================================================
# 10. PATTERN: Structured concurrency with TaskGroup (3.11+)
# ============================================================
async def fetch_with_group():
    print("\nTaskGroup (structured concurrency):")
    async with asyncio.TaskGroup() as tg:
        task1 = tg.create_task(fetch_data("api/a", 0.5))
        task2 = tg.create_task(fetch_data("api/b", 0.3))

    # All tasks guaranteed complete when exiting the block
    print(f"  Results: {task1.result()}, {task2.result()}")

asyncio.run(fetch_with_group())

# ============================================================
if __name__ == "__main__":
    print("\n✅ All async examples done!")
    print("   Note: Python's asyncio is similar to Node's event loop!")
