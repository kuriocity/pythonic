"""
NumPy Fundamentals
------------------
The backbone of ALL Python data science. Think of it as arrays on steroids.
Run: source .venv/bin/activate && python 12_numpy.py
"""

import numpy as np

# ============================================================
# 1. ARRAY CREATION — way more powerful than Python lists
# ============================================================
print("Array creation:")
a = np.array([1, 2, 3, 4, 5])
print(f"  1D array: {a}")
print(f"  Type: {type(a)}, dtype: {a.dtype}")

b = np.array([[1, 2, 3], [4, 5, 6]])
print(f"  2D array:\n{b}")

# Useful constructors
print(f"  Zeros: {np.zeros(5)}")
print(f"  Ones: {np.ones((2, 3))}")
print(f"  Identity:\n{np.eye(3)}")
print(f"  Range: {np.arange(0, 10, 2)}")
print(f"  Linspace: {np.linspace(0, 1, 5)}")  # 5 points from 0 to 1
print(f"  Random: {np.random.rand(5)}")
print(f"  Normal: {np.random.randn(5)}")  # Gaussian
print(f"  Random int: {np.random.randint(0, 10, (3, 3))}")

# ============================================================
# 2. SHAPES & RESHAPING — the #1 thing to master
# ============================================================
print("\nShapes & reshaping:")
a = np.arange(12)
print(f"  Original {a.shape}: {a}")

b = a.reshape(3, 4)
print(f"  Reshape to 3x4:\n{b}")

c = a.reshape(3, 2, 2)
print(f"  Reshape to 3x2x2:\n{c}")

# Transpose
print(f"  Transpose of 3x4:\n{b.T}")

# Flatten
print(f"  Flatten: {b.flatten()}")
print(f"  Ravel: {b.ravel()}")  # Same but may return view (faster)

# Add new axis
d = np.array([1, 2, 3])
print(f"  1D shape: {d.shape}")
print(f"  Newaxis col: {d[:, np.newaxis].shape}")  # (3, 1)
print(f"  Newaxis row: {d[np.newaxis, :].shape}")  # (1, 3)

# ============================================================
# 3. INDEXING & SLICING — like lists but more powerful
# ============================================================
print("\nIndexing & slicing:")
a = np.array([10, 20, 30, 40, 50, 60])
print(f"  Array: {a}")
print(f"  a[0]: {a[0]}")
print(f"  a[-1]: {a[-1]}")
print(f"  a[1:4]: {a[1:4]}")
print(f"  a[::2]: {a[::2]}")  # Every 2nd element
print(f"  a[::-1]: {a[::-1]}")  # Reversed

# 2D indexing
m = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(f"\n2D array:\n{m}")
print(f"  m[0, 0]: {m[0, 0]}")      # Row 0, col 0
print(f"  m[1, :]: {m[1, :]}")      # Entire row 1
print(f"  m[:, 2]: {m[:, 2]}")      # Entire col 2
print(f"  m[0:2, 1:]:\n{m[0:2, 1:]}")  # Sub-matrix

# Boolean indexing (HUGE)
data = np.array([10, 25, 30, 45, 50])
mask = data > 30
print(f"\n  Boolean mask: {mask}")
print(f"  Filtered: {data[mask]}")
print(f"  Or directly: {data[data > 30]}")

# Fancy indexing
indices = [0, 2, 4]
print(f"  Fancy idx: {data[indices]}")

# ============================================================
# 4. VECTORIZED OPERATIONS — no loops needed!
# ============================================================
print("\nVectorized operations:")
a = np.array([1, 2, 3, 4, 5])
b = np.array([10, 20, 30, 40, 50])

# Element-wise operations
print(f"  a + b = {a + b}")
print(f"  a * b = {a * b}")     # Element-wise, NOT dot product!
print(f"  a ** 2 = {a ** 2}")
print(f"  np.sqrt(a) = {np.sqrt(a)}")

# Comparison
print(f"  a > 3: {a > 3}")
print(f"  np.sum(a > 3): {np.sum(a > 3)}")  # Count True

# Aggregations
print(f"  sum: {np.sum(a)}")
print(f"  mean: {np.mean(a)}")
print(f"  std: {np.std(a)}")
print(f"  min: {np.min(a)}, max: {np.max(a)}")

# ============================================================
# 5. BROADCASTING — arrays of different shapes work together
# ============================================================
# THIS is what makes NumPy magical. No equivalent in JS.

print("\nBroadcasting:")
a = np.array([[1, 2, 3], [4, 5, 6]])  # (2, 3)
b = np.array([10, 20, 30])             # (3,)

# b is "broadcast" across rows of a
print(f"  (2,3) + (3,) = {a + b}")

# Add column vector to each row
c = np.array([[100], [200]])  # (2, 1)
print(f"  (2,3) + (2,1):\n{a + c}")

# Scalar broadcasting
print(f"  (2,3) + 100:\n{a + 100}")

# ============================================================
# 6. LINEAR ALGEBRA — built-in
# ============================================================
print("\nLinear algebra:")
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print(f"  Matrix multiply:\n{A @ B}")          # Or np.dot(A, B)
print(f"  Element multiply:\n{A * B}")
print(f"  Determinant: {np.linalg.det(A):.1f}")
print(f"  Inverse:\n{np.linalg.inv(A)}")

# Dot product
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(f"  Dot product: {np.dot(a, b)}")  # 1*4 + 2*5 + 3*6 = 32

# Norms
print(f"  L2 norm: {np.linalg.norm(a):.4f}")

# Eigendecomposition
eigenvalues, eigenvectors = np.linalg.eig(A)
print(f"  Eigenvalues: {eigenvalues}")

# ============================================================
# 7. STATISTICS — beyond basic aggregations
# ============================================================
print("\nStatistics:")
data = np.random.randn(1000)  # 1000 normal samples

print(f"  Mean: {np.mean(data):.4f}")
print(f"  Median: {np.median(data):.4f}")
print(f"  Std: {np.std(data):.4f}")
print(f"  Variance: {np.var(data):.4f}")
print(f"  Percentiles (25, 50, 75): {np.percentile(data, [25, 50, 75])}")

# Correlation
x = np.array([1, 2, 3, 4, 5])
y = np.array([2, 4, 5, 4, 5])
print(f"  Correlation: {np.corrcoef(x, y)[0, 1]:.4f}")

# Histogram
counts, bin_edges = np.histogram(data, bins=10)
print(f"  Histogram bins: {bin_edges[:3]}...")

# ============================================================
# 8. WHERE — conditional selection (like ternary for arrays)
# ============================================================
print("\nnp.where:")
a = np.array([1, 2, 3, 4, 5])
result = np.where(a > 3, "big", "small")
print(f"  np.where(a > 3, 'big', 'small'): {result}")

# Nested conditions
grades = np.array([85, 92, 78, 95, 88])
result = np.where(grades >= 90, "A",
         np.where(grades >= 80, "B",
         np.where(grades >= 70, "C", "F")))
print(f"  Grades: {result}")

# ============================================================
# 9. STACKING & SPLITTING — combining arrays
# ============================================================
print("\nStacking & splitting:")
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(f"  concatenate: {np.concatenate([a, b])}")
print(f"  vstack:\n{np.vstack([a, b])}")
print(f"  hstack: {np.hstack([a, b])}")

# Split
c = np.arange(10)
parts = np.split(c, 5)
print(f"  split: {parts}")

# ============================================================
# 10. PRACTICAL: Vectorized vs Loop performance
# ============================================================
import time

size = 1_000_000
a = np.random.rand(size)
b = np.random.rand(size)

# Loop approach (SLOW)
start = time.perf_counter()
result_loop = np.array([a[i] + b[i] for i in range(size)])
loop_time = time.perf_counter() - start

# NumPy approach (FAST)
start = time.perf_counter()
result_np = a + b
np_time = time.perf_counter() - start

print(f"\nPerformance comparison ({size:,} elements):")
print(f"  Python loop: {loop_time:.4f}s")
print(f"  NumPy vectorized: {np_time:.6f}s")
print(f"  Speedup: {loop_time / np_time:.0f}x faster!")

# ============================================================
if __name__ == "__main__":
    print("\n✅ All NumPy examples done!")
