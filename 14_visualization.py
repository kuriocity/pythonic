"""
Visualization — Matplotlib & Seaborn
-------------------------------------
Every data scientist needs to visualize data.
Run: source .venv/bin/activate && python 14_visualization.py
"""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend (no GUI needed)
import matplotlib.pyplot as plt
import seaborn as sns

# ============================================================
# 1. MATPLOTLIB BASICS — the foundation
# ============================================================
print("Matplotlib basics:")

# Figure and Axes — the two key objects
fig, ax = plt.subplots(figsize=(10, 6))

x = np.linspace(0, 10, 100)
ax.plot(x, np.sin(x), label='sin(x)', color='blue', linewidth=2)
ax.plot(x, np.cos(x), label='cos(x)', color='red', linestyle='--')
ax.set_xlabel('X axis')
ax.set_ylabel('Y axis')
ax.set_title('Sin & Cos')
ax.legend()
ax.grid(True, alpha=0.3)

plt.savefig('01_line_plot.png', dpi=100, bbox_inches='tight')
print("  Saved: 01_line_plot.png")
plt.close()

# ============================================================
# 2. SUBPLOTS — multiple plots in one figure
# ============================================================
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# Plot 1: Line
axes[0, 0].plot(x, np.sin(x), 'b-')
axes[0, 0].set_title('Line Plot')

# Plot 2: Scatter
scatter_x = np.random.randn(100)
scatter_y = np.random.randn(100)
colors = np.random.rand(100)
sizes = np.random.rand(100) * 200
axes[0, 1].scatter(scatter_x, scatter_y, c=colors, s=sizes, alpha=0.6, cmap='viridis')
axes[0, 1].set_title('Scatter Plot')

# Plot 3: Bar
categories = ['A', 'B', 'C', 'D', 'E']
values = [23, 45, 56, 78, 33]
axes[1, 0].bar(categories, values, color=['red', 'blue', 'green', 'orange', 'purple'])
axes[1, 0].set_title('Bar Chart')

# Plot 4: Histogram
data = np.random.randn(1000)
axes[1, 1].hist(data, bins=30, edgecolor='black', alpha=0.7)
axes[1, 1].set_title('Histogram')

plt.tight_layout()
plt.savefig('02_subplots.png', dpi=100, bbox_inches='tight')
print("  Saved: 02_subplots.png")
plt.close()

# ============================================================
# 3. SCATTER with regression — very common in ML
# ============================================================
np.random.seed(42)
x = np.random.rand(50) * 10
y = 2 * x + 3 + np.random.randn(50) * 2

fig, ax = plt.subplots(figsize=(8, 6))
ax.scatter(x, y, alpha=0.6, label='Data points')

# Fit and plot regression line
z = np.polyfit(x, y, 1)
p = np.poly1d(z)
ax.plot(sorted(x), p(sorted(x)), 'r--', label=f'y = {z[0]:.1f}x + {z[1]:.1f}')

ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_title('Scatter with Regression Line')
ax.legend()
plt.savefig('03_scatter_regression.png', dpi=100, bbox_inches='tight')
print("  Saved: 03_scatter_regression.png")
plt.close()

# ============================================================
# 4. SEABORN — higher-level, prettier by default
# ============================================================
# Load built-in dataset
tips = sns.load_dataset('tips')
print(f"\nSeaborn tips dataset shape: {tips.shape}")

# Distribution plot
fig, ax = plt.subplots(figsize=(8, 5))
sns.histplot(data=tips, x='total_bill', hue='sex', kde=True, ax=ax)
ax.set_title('Total Bill Distribution by Sex')
plt.savefig('04_seaborn_dist.png', dpi=100, bbox_inches='tight')
print("  Saved: 04_seaborn_dist.png")
plt.close()

# ============================================================
# 5. SEABORN — categorical plots
# ============================================================
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Box plot
sns.boxplot(data=tips, x='day', y='total_bill', hue='sex', ax=axes[0])
axes[0].set_title('Total Bill by Day & Sex')

# Violin plot
sns.violinplot(data=tips, x='day', y='total_bill', hue='sex', split=True, ax=axes[1])
axes[1].set_title('Violin Plot')

plt.tight_layout()
plt.savefig('05_seaborn_categorical.png', dpi=100, bbox_inches='tight')
print("  Saved: 05_seaborn_categorical.png")
plt.close()

# ============================================================
# 6. SEABORN — heatmap (correlation matrix)
# ============================================================
fig, ax = plt.subplots(figsize=(8, 6))
corr = tips[['total_bill', 'tip', 'size']].corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', center=0, ax=ax, fmt='.2f')
ax.set_title('Correlation Heatmap')
plt.savefig('06_heatmap.png', dpi=100, bbox_inches='tight')
print("  Saved: 06_heatmap.png")
plt.close()

# ============================================================
# 7. SEABORN — pairplot (all pairwise relationships)
# ============================================================
sns.pairplot(tips[['total_bill', 'tip', 'size', 'sex']], hue='sex', height=2.5)
plt.savefig('07_pairplot.png', dpi=100, bbox_inches='tight')
print("  Saved: 07_pairplot.png")
plt.close()

# ============================================================
# 8. STYLE & CUSTOMIZATION
# ============================================================
print("\nAvailable styles:", plt.style.available[:5], "...")

# Use a style
plt.style.use('seaborn-v0_8-darkgrid')
fig, ax = plt.subplots(figsize=(8, 5))
x = np.linspace(0, 10, 100)
ax.plot(x, np.sin(x), label='sin(x)')
ax.fill_between(x, np.sin(x) - 0.2, np.sin(x) + 0.2, alpha=0.3)
ax.set_title('Styled Plot with fill_between')
ax.legend()
plt.savefig('08_styled.png', dpi=100, bbox_inches='tight')
print("  Saved: 08_styled.png")
plt.close()

# ============================================================
# 9. ANNOTATIONS — adding text/arrows to plots
# ============================================================
fig, ax = plt.subplots(figsize=(8, 6))
x = np.linspace(0, 10, 100)
ax.plot(x, np.sin(x), 'b-')

# Annotate a point
ax.annotate('Peak',
            xy=(np.pi/2, 1),  # Point to annotate
            xytext=(np.pi/2 + 1, 0.5),  # Text position
            arrowprops=dict(arrowstyle='->', color='red'),
            fontsize=12,
            color='red')

ax.set_title('Plot with Annotation')
plt.savefig('09_annotated.png', dpi=100, bbox_inches='tight')
print("  Saved: 09_annotated.png")
plt.close()

# ============================================================
# 10. PRACTICAL: Visualizing ML Data
# ============================================================
from sklearn.datasets import make_classification, make_moons

# Classification dataset
X, y = make_classification(n_samples=200, n_features=2, n_redundant=0,
                           n_informative=2, random_state=42, n_clusters_per_class=1)

fig, axes = plt.subplots(1, 3, figsize=(15, 4))

# Raw data
axes[0].scatter(X[:, 0], X[:, 1], c=y, cmap='RdBu', alpha=0.6)
axes[0].set_title('Classification Data')

# Moons dataset
X_moons, y_moons = make_moons(n_samples=200, noise=0.1, random_state=42)
axes[1].scatter(X_moons[:, 0], X_moons[:, 1], c=y_moons, cmap='RdBu', alpha=0.6)
axes[1].set_title('Moons Dataset')

# Feature distributions
for i in range(2):
    axes[2].hist(X[y == 0, i], alpha=0.5, label=f'Class 0, Feature {i}')
    axes[2].hist(X[y == 1, i], alpha=0.5, label=f'Class 1, Feature {i}')
axes[2].set_title('Feature Distributions')
axes[2].legend(fontsize=8)

plt.tight_layout()
plt.savefig('10_ml_data.png', dpi=100, bbox_inches='tight')
print("  Saved: 10_ml_data.png")
plt.close()

# ============================================================
if __name__ == "__main__":
    print("\n✅ All visualization examples done!")
    print("   Check the .png files in your directory!")
    print("   Tip: Use 'plt.show()' instead of savefig() when running interactively")
