#!/usr/bin/env python3
"""qsvm_simulation_xor.py – QSVM vs classical SVM on XOR dataset."""

import numpy as np
from pathlib import Path
import time

from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, classification_report
import matplotlib.pyplot as plt

import pennylane as qml

BASE = Path("/home/rrmr/Desktop/RRMR/BProjects/BorelSIgmaInc/Projects/Research Projects/Kryptur/QuantIQ")

X = np.load(BASE / "X_normalised_xor.npy")
y = np.load(BASE / "y_labels_xor.npy")

# Subset 500 samples
np.random.seed(42)
idx = np.random.choice(len(X), 500, replace=False)
X_sub, y_sub = X[idx], y[idx]

X_train, X_test, y_train, y_test = train_test_split(X_sub, y_sub, test_size=0.2, random_state=42)

# --- Quantum kernel ---
n_qubits = 5
dev = qml.device("default.qubit", wires=n_qubits)

def angle_embedding(x):
    features = list(x)
    while len(features) < 32:
        features.append(0.0)
    for wire in range(n_qubits):
        for layer in range(6):
            idx = wire * 6 + layer
            if idx < 32:
                qml.RY(features[idx], wires=wire)
    for i in range(n_qubits - 1):
        qml.CNOT(wires=[i, i+1])
    for wire in range(n_qubits):
        qml.RX(features[wire % 32], wires=wire)

@qml.qnode(dev)
def kernel_circuit(x1, x2):
    angle_embedding(x1)
    qml.adjoint(angle_embedding)(x2)
    return qml.probs(wires=range(n_qubits))

def quantum_kernel_matrix(X1, X2):
    n1, n2 = len(X1), len(X2)
    K = np.zeros((n1, n2))
    for i in range(n1):
        for j in range(n2):
            probs = kernel_circuit(X1[i], X2[j])
            K[i, j] = probs[0]
    return K

print("Computing quantum training kernel...")
start = time.time()
K_train = quantum_kernel_matrix(X_train, X_train)
print(f"Done in {time.time()-start:.1f}s")

print("Computing quantum test kernel...")
start = time.time()
K_test = quantum_kernel_matrix(X_test, X_train)
print(f"Done in {time.time()-start:.1f}s")

# --- QSVM ---
qsvm = SVC(kernel='precomputed', probability=True, random_state=42)
qsvm.fit(K_train, y_train)
y_prob_q = qsvm.decision_function(K_test)
y_pred_q = qsvm.predict(K_test)
auc_q = roc_auc_score(y_test, y_prob_q)
print(f"QSVM AUC: {auc_q:.4f}")

# --- Classical RBF SVM ---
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

# --- Plot ---
plt.figure(figsize=(6,4))
bars = plt.bar(['Classical RBF','Quantum Kernel'], [auc_c, auc_q], color=['gray','teal'])
for b, v in zip(bars, [auc_c, auc_q]):
    plt.text(b.get_x()+b.get_width()/2, b.get_height()+0.02, f'{v:.3f}', ha='center')
plt.ylabel('AUC')
plt.title('XOR Lead Scoring: Classical vs Quantum SVM')
plt.ylim(0,1)
plt.tight_layout()
plot_path = BASE / "qsvm_vs_classical_auc_xor.png"
plt.savefig(plot_path)
print(f"Plot saved to {plot_path}")
