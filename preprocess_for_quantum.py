#!/usr/bin/env python3
"""preprocess_for_quantum.py – PCA + Normalisation for QuantIQ.

Loads synthetic leads.csv, isolates features & labels,
applies PCA to 32 components, normalises each row to unit length,
and saves the arrays (X_pca, y) for quantum encoding.
"""

import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from pathlib import Path

BASE_DIR = Path("/home/rrmr/Desktop/RRMR/BProjects/BorelSIgmaInc/Projects/Research Projects/Kryptur/QuantIQ")

# Load data
df = pd.read_csv(BASE_DIR / "leads.csv")
y = df["high_intent"].values
feature_cols = [col for col in df.columns if col not in ("lead_id", "high_intent")]
X = df[feature_cols].values

# Standardise
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# PCA to 32 dimensions
pca = PCA(n_components=32, random_state=42)
X_pca = pca.fit_transform(X_scaled)

# Normalise each row to unit length (for amplitude encoding)
row_norms = np.linalg.norm(X_pca, axis=1, keepdims=True)
row_norms[row_norms == 0] = 1  # avoid division by zero
X_normalised = X_pca / row_norms

# Save
np.save(BASE_DIR / "X_normalised.npy", X_normalised)
np.save(BASE_DIR / "y_labels.npy", y)
print(f"Saved X_normalised.npy (shape {X_normalised.shape}) and y_labels.npy (shape {y.shape})")
print(f"Explained variance ratio (first 5): {pca.explained_variance_ratio_[:5]}")
print(f"Total variance retained: {np.sum(pca.explained_variance_ratio_):.3f}")
