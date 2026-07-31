# Pythonic

Learn Python **the right way** — for developers who already code, but need Python concepts.

**Not** a syntax intro. **Is** core Python idioms, patterns, and specializations (ML/Backend/Data).

---

## 🎯 Who This Is For

- ✅ You code in **JavaScript, Java, Go, C#**, etc. (syntax is familiar)
- ✅ You want **Python idioms** (generators, decorators, context managers, async)
- ✅ You need **real-world paths**: ML, data science, or backend
- ❌ You're new to programming (use Python.org tutorials first)
- ❌ You want to build a full app today (we skip frameworks)

---

## 📚 Modules (read top-to-bottom)

### Foundation (Get Python's Weirdness)
1. **01_pythonic_quirks.py** — What's different from your language
   - *Dynamic typing, truthiness, slice assignment, unpacking*
2. **02_data_structures.py** — Lists, dicts, sets (faster than you think)
   - *Comprehensions, slicing tricks, when to use what*

### Python Superpowers (Why People Use It)
3. **03_decorators.py** — Wrap functions like middleware
   - *@ syntax, stacking, parameterized decorators*
4. **04_generators.py** — Lazy evaluation & memory efficiency
   - *yield, generator expressions, why they matter*
5. **05_context_managers.py** — Resource cleanup (with statement)
   - *File handles, locks, temporary state*

### The Advanced Stuff (Scaling & Correctness)
6. **06_type_hints.py** — Optional typing (not like TypeScript)
   - *Static analysis, IDE help, zero runtime cost*
7. **07_async.py** — Async/await for I/O (not threads)
   - *Coroutines, event loops, concurrency patterns*
8. **08_advanced_oop.py** — Metaclasses, descriptors, MRO
   - *When inheritance gets spicy*
9. **09_functional.py** — map/filter/reduce, functools
   - *Functional style in Python*
10. **10_memory_perf.py** — Profiling, slots, caching
    - *Make code fast (usually not needed)*
11. **11_truly_advanced.py** — Edge cases & deep internals
    - *AST, bytecode, monkey-patching (don't overuse)*

### Data & ML (The "Why" Python Owns This Space)
12. **12_numpy.py** — Vectorized math (fast arrays)
    - *Broadcasting, indexing, why NumPy exists*
13. **13_pandas.py** — Tabular data (SQL-like but in code)
    - *DataFrames, groupby, merging datasets*
14. **14_visualization.py** — Matplotlib/Seaborn/Plotly
    - *Draw insights from data*
15. **15_scikit_learn.py** — Classical ML (XGBoost, trees, clustering)
    - *Sklearn patterns, cross-validation, pipelines*
16. **16_pytorch.py** — Neural networks (deep learning)
    - *Tensors, autograd, building models*

---

## 🚀 How to Use This

```bash
# Clone & navigate
git clone <this-repo>
cd pythonic

# Pick a file, read it top-to-bottom
python 01_pythonic_quirks.py
python 03_decorators.py
# ... etc
```

**Each file is standalone**. Run it. Read the code. Comments explain the why. Examples are runnable.

---

## 💡 Learning Path by Goal

### **I want to do ML/AI**
1. Start: 01, 02 (Python basics)
2. Jump to: 12, 13, 15, 16 (numpy → pandas → sklearn → pytorch)
3. Bonus: 04 (generators for large datasets), 06 (type hints for clarity)

### **I want to build backends/APIs**
1. Start: 01, 02 (Python basics)
2. Essential: 03 (decorators), 05 (context managers), 07 (async)
3. Scale: 10 (performance), 11 (internals)
4. Skip: 12-16 (not needed for web)

### **I want to understand Python deeply**
1. Ordered: 01 → 02 → 03 → 04 → 05 → 06 → 07 → 08 → 09 → 10 → 11
2. Then optional: 12-16 (only if interested in data/ML)

---

## 🔥 Quick Reference: Python > Your Language

| Concept | Your Language | Python |
|---------|---------------|--------|
| **Loop with index** | `for(int i=0; i<len; i++)` | `for i, item in enumerate(list):` |
| **Array slicing** | `arr.slice(1, 3)` | `arr[1:3]` (and so much more) |
| **Multiple returns** | Custom class or array | `return x, y, z` (automatic unpacking) |
| **List filtering** | `.filter()` method | `[x for x in list if x > 5]` (comprehension) |
| **Lazy evaluation** | None (eager) | `(x for x in list if x > 5)` (generator) |
| **Resource cleanup** | try/finally | `with open() as f:` (automatic) |
| **Optional typing** | Full type system | `def foo(x: int) -> str:` (hints only) |
| **Concurrency** | Threads / Promises | `async def foo():` (single-threaded!) |

---

## 📖 Reading Strategy (ADHD-Friendly)

- **Skim first**: Read each file's comments, ignore code initially
- **Run it**: `python filename.py` — see output
- **Ask questions**: Why does this work? Why would you use this?
- **Experiment**: Modify code, break it, fix it
- **Skip if bored**: Come back later. Modules are independent.

---

## ⚡ Common Python Traps (From Your Language)

1. **List copy is shallow** — `x = [1, [2]]; y = x` → they share the inner list
2. **Mutable default args** — `def foo(x=[]):` reuses the same list each call
3. **Late binding in loops** — `[lambda: i for i in range(3)]` → all lambdas see `i=2`
4. **No real privacy** — Everything is accessible (by convention: prefix with `_`)
5. **Whitespace matters** — `if x:\n    pass` (indentation is syntax, not style)

---

## 🛠️ To Run Examples

```bash
# Python 3.9+ required
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install numpy pandas matplotlib scikit-learn torch

# Then run any file
python 12_numpy.py
```

---

## 📌 Key Takeaways

- **Python is batteries-included** — standard library is huge
- **Readability > cleverness** — "explicit is better than implicit"
- **Pragmatic typing** — use type hints for clarity, not enforcement
- **Performance rarely matters** — profile first, optimize second
- **The community matters** — PyPI (package ecosystem) is why Python wins

---

## What's NOT Here

- Django/FastAPI (web frameworks) — learn Python first
- Jupyter/Notebooks — learn .py files first
- Virtual environments setup — assumed you know this
- "Hello world" — if you need this, read Python.org docs

---

Made for developers who already code. Questions? Run the code. Read the comments. Break it. Learn.