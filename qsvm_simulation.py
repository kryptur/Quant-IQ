#!/usr/bin/env python3
"""qsvm_simulation.py – Quantum Kernel SVM vs Classical SVM for QuantIQ.

Uses a small subset (500 samples) of the PCA‑normalised lead features.
Builds a quantum kernel with PennyLane (angle encoding + BasicEntangler),
trains a QSVM, and compares AUC with a classical RBF SVM.
"""

import numpy as np
from pathlib import Path
import time

from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, classification_report
import matplotlib.pyplot as plt

import pennylane as qml
from pennylane import numpy as pnp

BASE_DIR = Path("/home/rrmr/Desktop/RRMR/BProjects/BorelSIgmaInc/Projects/Research Projects/Kryptur/QuantIQ")

# Load data
X = np.load(BASE_DIR / "X_normalised.npy")
y = np.load(BASE_DIR / "y_labels.npy")

# Use a subset for demonstration (500 samples) to keep computation manageable
np.random.seed(42)
indices = np.random.choice(len(X), size=500, replace=False)
X_sub = X[indices]
y_sub = y[indices]

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X_sub, y_sub, test_size=0.2, random_state=42)

# --- Quantum Kernel Definition ---
n_qubits = 5  # 32 = 2^5 amplitudes
dev = qml.device("default.qubit", wires=n_qubits)

def angle_embedding(x):
    """Encode 32 features into 5 qubits using RX, RY rotations per qubit."""
    # Reshape into (5, 6) to distribute 32 features unevenly, pad if needed
    features = list(x)
    while len(features) < 32:
        features.append(0.0)
    # We'll use a layered encoding: each qubit gets a sequence of rotations
    for wire in range(n_qubits):
        for layer in range(6):  # 5*6=30, plus last 2 features to first qubit
            idx = wire * 6 + layer
            if idx < 32:
                qml.RY(features[idx], wires=wire)
    # Add entanglement
    for i in range(n_qubits - 1):
        qml.CNOT(wires=[i, i+1])
    # Additional RX layer for non-linearity
    for wire in range(n_qubits):
        qml.RX(features[wire % len(features)], wires=wire)

@qml.qnode(dev)
def kernel_circuit(x1, x2):
    """Quantum kernel via inversion test: |⟨ψ(x1)|ψ(x2)⟩|²"""
    angle_embedding(x1)
    qml.adjoint(angle_embedding)(x2)
    return qml.probs(wires=range(n_qubits))

def quantum_kernel_matrix(X1, X2):
    """Compute Gram matrix of quantum kernel."""
    n1, n2 = len(X1), len(X2)
    K = np.zeros((n1, n2))
    for i in range(n1):
        for j in range(n2):
            probs = kernel_circuit(X1[i], X2[j])
            K[i, j] = probs[0]  # probability of all-zero state
    return K

# --- Compute kernel matrices ---
print("Computing quantum kernel matrix for training set...")
start = time.time()
K_train = quantum_kernel_matrix(X_train, X_train)
print(f"Training kernel computed in {time.time() - start:.1f} seconds.")

print("Computing quantum kernel matrix for test set...")
start = time.time()
K_test = quantum_kernel_matrix(X_test, X_train)
print(f"Test kernel computed in {time.time() - start:.1f} seconds.")

# --- Quantum SVM (with precomputed kernel) ---
qsvm = SVC(kernel='precomputed', probability=True, random_state=42)
qsvm.fit(K_train, y_train)
y_pred_qsvm = qsvm.predict(K_test)
y_prob_qsvm = qsvm.decision_function(K_test)
auc_qsvm = roc_auc_score(y_test, y_prob_qsvm)
print(f"QSVM AUC: {auc_qsvm:.4f}")

# --- Classical RBF SVM for comparison ---
clf_rbf = SVC(kernel='rbf', probability=True, random_state=42)
clf_rbf.fit(X_train, y_train)
y_pred_rbf = clf_rbf.predict(X_test)
y_prob_rbf = clf_rbf.decision_function(X_test)
auc_rbf = roc_auc_score(y_test, y_prob_rbf)
print(f"Classical RBF SVM AUC: {auc_rbf:.4f}")

# --- Classification Reports ---
print("\nQuantum SVM Classification Report:")
print(classification_report(y_test, y_pred_qsvm))
print("Classical RBF SVM Classification Report:")
print(classification_report(y_test, y_pred_rbf))

# --- Simple bar chart comparing AUC ---
plt.figure(figsize=(6, 4))
bars = plt.bar(['Classical RBF SVM', 'Quantum Kernel SVM'], [auc_rbf, auc_qsvm], color=['gray', 'teal'])
plt.ylabel('AUC')
plt.title('Lead Scoring: Classical vs Quantum SVM')
plt.ylim(0, 1)
# Add values on bars
for bar, val in zip(bars, [auc_rbf, auc_qsvm]):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.02, f'{val:.3f}', ha='center')
plt.tight_layout()
output_plot = BASE_DIR / "qsvm_vs_classical_auc.png"
plt.savefig(output_plot)
print(f"Plot saved to {output_plot}")
plt.show()
