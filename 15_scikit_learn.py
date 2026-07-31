"""
Scikit-Learn — Machine Learning
--------------------------------
The standard ML library in Python. Covers the full ML workflow.
Run: source .venv/bin/activate && python 15_scikit_learn.py
"""

import numpy as np
import pandas as pd
from sklearn import datasets
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.preprocessing import StandardScaler, LabelEncoder, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.metrics import (
    accuracy_score, classification_report, confusion_matrix,
    mean_squared_error, r2_score
)

# ============================================================
# 1. LOAD A DATASET — iris is the "hello world" of ML
# ============================================================
print("Loading iris dataset:")
iris = datasets.load_iris()
X = pd.DataFrame(iris.data, columns=iris.feature_names)
y = pd.Series(iris.target, name='species')

print(f"  Shape: {X.shape}")
print(f"  Features: {list(X.columns)}")
print(f"  Classes: {iris.target_names}")
print(f"  Class distribution:\n{y.value_counts().sort_index()}")
print(f"\n  First 5 rows:\n{X.head()}")

# ============================================================
# 2. TRAIN/TEST SPLIT — ALWAYS split your data
# ============================================================
print("\nTrain/test split:")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y  # stratify keeps class balance
)
print(f"  Train: {X_train.shape[0]} samples")
print(f"  Test: {X_test.shape[0]} samples")

# ============================================================
# 3. LOGISTIC REGRESSION — simple but effective
# ============================================================
from sklearn.linear_model import LogisticRegression

print("\n--- Logistic Regression ---")
model = LogisticRegression(max_iter=200)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
print(f"  Accuracy: {accuracy_score(y_test, y_pred):.2%}")
print(f"  Classification report:\n{classification_report(y_test, y_pred, target_names=iris.target_names)}")

# ============================================================
# 4. DECISION TREE — interpretable model
# ============================================================
from sklearn.tree import DecisionTreeClassifier

print("--- Decision Tree ---")
dt_model = DecisionTreeClassifier(max_depth=3, random_state=42)
dt_model.fit(X_train, y_train)

y_pred = dt_model.predict(X_test)
print(f"  Accuracy: {accuracy_score(y_test, y_pred):.2%}")

# Feature importance (what matters most?)
importances = pd.Series(dt_model.feature_importances_, index=iris.feature_names)
print(f"  Feature importances:\n{importances.sort_values(ascending=False)}")

# ============================================================
# 5. RANDOM FOREST — ensemble of trees (usually better)
# ============================================================
from sklearn.ensemble import RandomForestClassifier

print("\n--- Random Forest ---")
rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)

y_pred = rf_model.predict(X_test)
print(f"  Accuracy: {accuracy_score(y_test, y_pred):.2%}")

importances = pd.Series(rf_model.feature_importances_, index=iris.feature_names)
print(f"  Feature importances:\n{importances.sort_values(ascending=False)}")

# ============================================================
# 6. CROSS-VALIDATION — more robust evaluation
# ============================================================
print("\nCross-validation (5-fold):")
cv_scores = cross_val_score(rf_model, X, y, cv=5, scoring='accuracy')
print(f"  Scores: {cv_scores}")
print(f"  Mean: {cv_scores.mean():.2%} (+/- {cv_scores.std():.2%})")

# ============================================================
# 7. HYPERPARAMETER TUNING — GridSearchCV
# ============================================================
print("\nGrid search (finding best params):")
param_grid = {
    'n_estimators': [50, 100],
    'max_depth': [3, 5, 10, None],
    'min_samples_split': [2, 5]
}

grid_search = GridSearchCV(
    RandomForestClassifier(random_state=42),
    param_grid,
    cv=3,
    scoring='accuracy',
    n_jobs=-1,  # Use all CPU cores
    verbose=0
)
grid_search.fit(X_train, y_train)

print(f"  Best params: {grid_search.best_params_}")
print(f"  Best CV score: {grid_search.best_score_:.2%}")
print(f"  Test score: {grid_search.score(X_test, y_test):.2%}")

# ============================================================
# 8. PREPROCESSING — scaling, encoding
# ============================================================
print("\nPreprocessing:")

# Scaling — many algorithms require it!
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)  # fit on train only!
X_test_scaled = scaler.transform(X_test)        # transform test

print(f"  Before scaling — mean: {X_train.mean().iloc[0]:.2f}, std: {X_train.std().iloc[0]:.2f}")
print(f"  After scaling — mean: {X_train_scaled[:, 0].mean():.2f}, std: {X_train_scaled[:, 0].std():.2f}")

# Label encoding
le = LabelEncoder()
y_encoded = le.fit_transform(['cat', 'dog', 'bird', 'cat', 'dog'])
print(f"  Label encoding: {le.classes_} -> {y_encoded}")

# One-hot encoding
ohe = OneHotEncoder(sparse_output=False)
categories = np.array(['red', 'blue', 'green', 'red']).reshape(-1, 1)
encoded = ohe.fit_transform(categories)
print(f"  One-hot encoding:\n{encoded}")

# ============================================================
# 9. PIPELINE — chain preprocessing + model (CRITICAL!)
# ============================================================
print("\nPipeline (preprocessing + model):")

# This is the RIGHT way to do ML — prevents data leakage
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('classifier', RandomForestClassifier(n_estimators=100, random_state=42))
])

pipeline.fit(X_train, y_train)
y_pred = pipeline.predict(X_test)
print(f"  Pipeline accuracy: {accuracy_score(y_test, y_pred):.2%}")

# ============================================================
# 10. COLUMN TRANSFORMER — mixed data types
# ============================================================
print("\nColumn transformer (mixed types):")

# Simulate mixed data
df_mixed = pd.DataFrame({
    'age': [25, 30, 35, 28],
    'salary': [50000, 60000, 70000, 55000],
    'city': ['NYC', 'LA', 'NYC', 'SF'],
    'education': ['BS', 'MS', 'PhD', 'BS']
})

# Different preprocessing for different column types
preprocessor = ColumnTransformer([
    ('num', StandardScaler(), ['age', 'salary']),
    ('cat', OneHotEncoder(drop='first'), ['city', 'education'])
])

X_transformed = preprocessor.fit_transform(df_mixed)
print(f"  Original shape: {df_mixed.shape}")
print(f"  Transformed shape: {X_transformed.shape}")

# ============================================================
# 11. REGRESSION — predicting continuous values
# ============================================================
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import GradientBoostingRegressor

print("\n--- Regression ---")
# Boston-like dataset
X_reg, y_reg = datasets.make_regression(n_samples=200, n_features=5, noise=10, random_state=42)
X_reg_train, X_reg_test, y_reg_train, y_reg_test = train_test_split(X_reg, y_reg, test_size=0.2)

# Linear Regression
lr = LinearRegression()
lr.fit(X_reg_train, y_reg_train)
y_reg_pred = lr.predict(X_reg_test)
print(f"  Linear Regression R²: {r2_score(y_reg_test, y_reg_pred):.2%}")
print(f"  RMSE: {np.sqrt(mean_squared_error(y_reg_test, y_reg_pred)):.2f}")

# Gradient Boosting (usually better)
gbr = GradientBoostingRegressor(n_estimators=100, random_state=42)
gbr.fit(X_reg_train, y_reg_train)
y_reg_pred = gbr.predict(X_reg_test)
print(f"  Gradient Boosting R²: {r2_score(y_reg_test, y_reg_pred):.2%}")
print(f"  RMSE: {np.sqrt(mean_squared_error(y_reg_test, y_reg_pred)):.2f}")

# ============================================================
# 12. CLUSTERING — unsupervised learning
# ============================================================
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs

print("\n--- Clustering (KMeans) ---")
# Generate clustered data
X_blob, y_blob = make_blobs(n_samples=300, centers=4, cluster_std=0.60, random_state=42)

kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
clusters = kmeans.fit_predict(X_blob)

print(f"  Cluster centers:\n{kmeans.cluster_centers_}")
print(f"  Inertia (within-cluster sum of squares): {kmeans.inertia_:.2f}")

# ============================================================
# 13. SAVING MODELS — joblib
# ============================================================
import joblib

print("\nSaving model:")
joblib.dump(pipeline, 'model_pipeline.joblib')
loaded_model = joblib.load('model_pipeline.joblib')
print(f"  Loaded model accuracy: {accuracy_score(y_test, loaded_model.predict(X_test)):.2%}")

# ============================================================
# 14. FULL ML WORKFLOW SUMMARY
# ============================================================
print("\n" + "="*50)
print("ML WORKFLOW SUMMARY:")
print("="*50)
print("1. Load data")
print("2. Explore & visualize")
print("3. Split into train/test")
print("4. Preprocess (scale, encode)")
print("5. Train model(s)")
print("6. Evaluate (cross-val, metrics)")
print("7. Tune hyperparameters")
print("8. Final evaluation on test set")
print("9. Save model")
print("="*50)

# Cleanup
import os
if os.path.exists('model_pipeline.joblib'):
    os.remove('model_pipeline.joblib')

if __name__ == "__main__":
    print("\n✅ All scikit-learn examples done!")
