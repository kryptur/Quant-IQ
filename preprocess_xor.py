#!/usr/bin/env python3
"""preprocess_xor.py – PCA + padding + normalisation for XOR dataset."""

import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from pathlib import Path

BASE = Path("/home/rrmr/Desktop/RRMR/BProjects/BorelSIgmaInc/Projects/Research Projects/Kryptur/QuantIQ")

df = pd.read_csv(BASE / "leads_xor.csv")
y = df["high_intent"].values
feat_cols = [c for c in df.columns if c not in ("lead_id", "high_intent")]
X = df[feat_cols].values

# Standardize
X_scaled = StandardScaler().fit_transform(X)
n_feat = X.shape[1]  # 22

# PCA: keep all components to retain the XOR signal
pca = PCA(n_components=n_feat, random_state=42)
X_pca = pca.fit_transform(X_scaled)

# Pad to 32
X_padded = np.zeros((X_pca.shape[0], 32))
X_padded[:, :n_feat] = X_pca

# Row‑wise L2 normalization
norms = np.linalg.norm(X_padded, axis=1, keepdims=True)
norms[norms == 0] = 1
X_norm = X_padded / norms

np.save(BASE / "X_normalised_xor.npy", X_norm)
np.save(BASE / "y_labels_xor.npy", y)
print(f"Saved X_normalised_xor.npy {X_norm.shape}, y_labels_xor.npy {y.shape}")
print(f"Explained variance (first 5): {pca.explained_variance_ratio_[:5]}")
print(f"Total PCA variance retained: {np.sum(pca.explained_variance_ratio_):.3f}")
