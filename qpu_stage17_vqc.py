#!/usr/bin/env python3
"""QPU Stage 17 – Variational Quantum Classifier (VQC) on real‑trade data."""

import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, classification_report
import pennylane as qml
from pennylane import numpy as pnp
from pathlib import Path

BASE = Path("/home/rrmr/Desktop/RRMR/BProjects/BorelSIgmaInc/Projects/Research Projects/Kryptur/QuantIQ")

# Load data, tiny subset
X_all = np.load(BASE / "X_real_trade.npy")
y_all = np.load(BASE / "y_real_trade.npy")
idx = np.random.choice(len(X_all), 100, replace=False)
X, y = X_all[idx], y_all[idx]
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42)

n_qubits = 4
dev = qml.device("default.qubit", wires=n_qubits)

@qml.qnode(dev)
def vqc(x, params):
    # Amplitude encoding (16 dims from first 16 features of the 32‑dim vector)
    qml.AmplitudeEmbedding(x[:2**n_qubits], wires=range(n_qubits), normalize=True)
    # Variational layers
    for layer in range(2):
        for i in range(n_qubits):
            qml.RY(params[layer * 2 * n_qubits + i], wires=i)
        for i in range(n_qubits - 1):
            qml.CNOT(wires=[i, i+1])
        for i in range(n_qubits):
            qml.RY(params[layer * 2 * n_qubits + n_qubits + i], wires=i)
    return qml.expval(qml.PauliZ(0))

params = pnp.random.randn(4 * n_qubits, requires_grad=True)
opt = qml.AdamOptimizer(stepsize=0.1)

def cost(p, X_batch, y_batch):
    preds = pnp.array([vqc(x, p) for x in X_batch])
    return pnp.mean((preds - y_batch) ** 2)

print("Training VQC...")
for epoch in range(30):
    for i in range(0, len(X_tr), 8):
        params = opt.step(lambda p: cost(p, X_tr[i:i+8], y_tr[i:i+8]), params)
    if epoch % 10 == 0:
        print(f"  Epoch {epoch}: cost = {cost(params, X_tr, y_tr):.4f}")

probs = np.array([vqc(x, params) for x in X_te])
preds = (probs > 0.5).astype(int)
auc = roc_auc_score(y_te, probs)
print(f"VQC AUC: {auc:.4f}")
print(classification_report(y_te, preds))
