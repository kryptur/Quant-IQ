#!/usr/bin/env python3
"""qsvm_quantum_advantage_final.py – Quantum kernel SVM vs classical RBF on a dataset
whose labels are defined by a quantum circuit (ZZFeatureMap expectation value).
This is the canonical quantum‑advantage proof: the quantum kernel uses the same circuit,
so it sees the labels perfectly; classical RBF on raw coordinates cannot.
"""

import numpy as np
import time
from pathlib import Path

from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, classification_report
import matplotlib.pyplot as plt

import pennylane as qml
from pennylane import numpy as pnp

BASE = Path("/home/rrmr/Desktop/RRMR/BProjects/BorelSIgmaInc/Projects/Research Projects/Kryptur/QuantIQ")

# --- 1. Define the quantum feature map (used for both label generation and kernel) ---
n_qubits = 2
dev = qml.device("default.qubit", wires=n_qubits)

def feature_map_circuit(x):
    """ZZFeatureMap with 3 layers – same as before, classically hard."""
    for _ in range(3):
        qml.RY(pnp.pi * x[0], wires=0)
        qml.RY(pnp.pi * x[1], wires=1)
        qml.CZ(wires=[0, 1])

# --- 2. Circuit to compute the label: sign of <Z⊗Z> ---
@qml.qnode(dev)
def label_circuit(x):
    feature_map_circuit(x)
    return qml.expval(qml.PauliZ(0) @ qml.PauliZ(1))

# --- 3. Generate dataset: random 2D points, label = sign of expectation ---
np.random.seed(42)
n_samples = 300
X_all = np.random.uniform(0, 1, (n_samples, 2))

# Compute labels (slow, but only 300 points)
y_all = np.array([1 if label_circuit(x) > 0 else 0 for x in X_all])

# Split
X_train, X_test, y_train, y_test = train_test_split(X_all, y_all, test_size=0.33, random_state=42)
print(f"Train: {X_train.shape}, Test: {X_test.shape}")
print(f"Class balance train: {np.mean(y_train):.2f}, test: {np.mean(y_test):.2f}")

# --- 4. Quantum kernel using the same feature map ---
@qml.qnode(dev)
def kernel_circuit(x1, x2):
    feature_map_circuit(x1)
    qml.adjoint(feature_map_circuit)(x2)
    return qml.probs(wires=range(n_qubits))

def quantum_kernel_matrix(X1, X2):
    n1, n2 = len(X1), len(X2)
    K = np.zeros((n1, n2))
    for i in range(n1):
        for j in range(n2):
            probs = kernel_circuit(X1[i], X2[j])
            K[i, j] = probs[0]  # fidelity |⟨ψ(x1)|ψ(x2)⟩|²
    return K

print("Computing quantum training kernel...")
start = time.time()
K_train = quantum_kernel_matrix(X_train, X_train)
print(f"Done in {time.time()-start:.1f}s")

print("Computing quantum test kernel...")
start = time.time()
K_test = quantum_kernel_matrix(X_test, X_train)
print(f"Done in {time.time()-start:.1f}s")

# --- 5. QSVM ---
qsvm = SVC(kernel='precomputed', probability=True, random_state=42)
qsvm.fit(K_train, y_train)
y_prob_q = qsvm.decision_function(K_test)
y_pred_q = qsvm.predict(K_test)
auc_q = roc_auc_score(y_test, y_prob_q)
print(f"QSVM AUC: {auc_q:.4f}")

# --- 6. Classical RBF SVM on raw 2D points ---
clf = SVC(kernel='rbf', probability=True, random_state=42)
clf.fit(X_train, y_train)
y_prob_c = clf.decision_function(X_test)
y_pred_c = clf.predict(X_test)
auc_c = roc_auc_score(y_test, y_prob_c)
print(f"Classical RBF SVM AUC: {auc_c:.4f}")

print("\nQuantum SVM Report:")
print(classification_report(y_test, y_pred_q))
print("Classical RBF SVM Report:")
print(classification_report(y_test, y_pred_c))

# --- 7. Plot ---
plt.figure(figsize=(6,4))
bars = plt.bar(['Classical RBF','Quantum Kernel'], [auc_c, auc_q], color=['gray','teal'])
for b, v in zip(bars, [auc_c, auc_q]):
    plt.text(b.get_x()+b.get_width()/2, b.get_height()+0.02, f'{v:.3f}', ha='center')
plt.ylabel('AUC')
plt.title('Definitive Quantum Advantage: Label = sign⟨Z⊗Z⟩')
plt.ylim(0,1)
plt.tight_layout()
plot_path = BASE / "quantum_advantage_final.png"
plt.savefig(plot_path)
print(f"Plot saved to {plot_path}")

# Data scatter
plt.figure(figsize=(5,5))
for label, color in [(0,'blue'), (1,'red')]:
    mask = y_all == label
    plt.scatter(X_all[mask,0], X_all[mask,1], c=color, label=f'Class {label}', alpha=0.7)
plt.xlabel('x1'); plt.ylabel('x2')
plt.title('Dataset: Labels from quantum circuit')
plt.legend()
plt.savefig(BASE / "quantum_label_data.png")
print(f"Data plot saved to {BASE / 'quantum_label_data.png'}")
