#!/usr/bin/env python3
"""QPU Stage 2 – QSVM on real‑trade data (simulated)."""

import numpy as np, time
from pathlib import Path
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, classification_report
import matplotlib.pyplot as plt
import pennylane as qml
from pennylane import numpy as pnp

BASE = Path("/home/rrmr/Desktop/RRMR/BProjects/BorelSIgmaInc/Projects/Research Projects/Kryptur/QuantIQ")
X_all = np.load(BASE / "X_real_trade.npy")
y_all = np.load(BASE / "y_real_trade.npy")
print(f"Real‑trade data: {X_all.shape}, high‑intent ratio {y_all.mean():.3f}")

np.random.seed(42)
idx = np.random.choice(len(X_all), 500, replace=False)
X, y = X_all[idx], y_all[idx]
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42)

n_qubits = 5
dev = qml.device("default.qubit", wires=n_qubits)

def feature_map(x):
    features = list(x)
    while len(features) < 32:
        features.append(0.0)
    for _ in range(3):
        for wire in range(n_qubits):
            qml.RY(pnp.pi * features[wire], wires=wire)
        for i in range(n_qubits - 1):
            qml.CZ(wires=[i, i+1])

@qml.qnode(dev)
def kernel_circuit(x1, x2):
    feature_map(x1)
    qml.adjoint(feature_map)(x2)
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
t0 = time.time()
K_train = quantum_kernel_matrix(X_tr, X_tr)
print(f"Training kernel: {time.time()-t0:.1f}s")
print("Computing quantum test kernel...")
t0 = time.time()
K_test = quantum_kernel_matrix(X_te, X_tr)
print(f"Test kernel: {time.time()-t0:.1f}s")

qsvm = SVC(kernel='precomputed', probability=True, random_state=42)
qsvm.fit(K_train, y_tr)
y_prob_q = qsvm.decision_function(K_test)
auc_q = roc_auc_score(y_te, y_prob_q)
print(f"QSVM AUC (real trade): {auc_q:.4f}")

clf = SVC(kernel='rbf', probability=True, random_state=42)
clf.fit(X_tr, y_tr)
y_prob_c = clf.decision_function(X_te)
auc_c = roc_auc_score(y_te, y_prob_c)
print(f"Classical RBF AUC: {auc_c:.4f}")

print("\nQuantum SVM Report:\n", classification_report(y_te, qsvm.predict(K_test)))
print("Classical RBF Report:\n", classification_report(y_te, clf.predict(X_te)))

plt.figure(figsize=(6,4))
bars = plt.bar(['Classical RBF','Quantum Kernel'], [auc_c, auc_q], color=['gray','teal'])
for b, v in zip(bars, [auc_c, auc_q]):
    plt.text(b.get_x()+b.get_width()/2, b.get_height()+0.01, f'{v:.3f}', ha='center')
plt.ylabel('AUC'); plt.title('Real‑Trade Lead Scoring (Simulated QPU)')
plt.ylim(0,1); plt.tight_layout()
plt.savefig(BASE / "qpu_stage2_auc.png")
print("Plot saved.")
