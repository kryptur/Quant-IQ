#!/usr/bin/env python3
"""QPU Stage 9 – Quantum Neural Network (QNN) classifier on real‑trade data."""

import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, classification_report
import pennylane as qml
from pennylane import numpy as pnp
import json
from pathlib import Path

BASE = Path("/home/rrmr/Desktop/RRMR/BProjects/BorelSIgmaInc/Projects/Research Projects/Kryptur/QuantIQ")

# Load real‑trade data, subset 200 for training
X_all = np.load(BASE / "X_real_trade.npy")
y_all = np.load(BASE / "y_real_trade.npy")
np.random.seed(42)
idx = np.random.choice(len(X_all), 200, replace=False)
X, y = X_all[idx], y_all[idx]
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42)

n_qubits = 5
dev = qml.device("default.qubit", wires=n_qubits)

@qml.qnode(dev)
def qnn_circuit(x, params):
    # Data re‑uploading: encode features twice
    for layer in range(2):
        for i in range(n_qubits):
            qml.RY(x[i % len(x)] * pnp.pi, wires=i)
        for i in range(n_qubits - 1):
            qml.CNOT(wires=[i, i+1])
        # Parameterised rotations
        for i in range(n_qubits):
            qml.RY(params[layer * n_qubits + i], wires=i)
    return qml.expval(qml.PauliZ(0))

# Train
np.random.seed(0)
params = pnp.random.randn(2 * n_qubits, requires_grad=True)
opt = qml.AdamOptimizer(stepsize=0.05)
batch_size = 10
losses = []

def cost(params, X_batch, y_batch):
    preds = pnp.array([qnn_circuit(x, params) for x in X_batch])
    return pnp.mean((preds - y_batch) ** 2)

print("Training QNN...")
for epoch in range(50):
    for i in range(0, len(X_tr), batch_size):
        X_batch = X_tr[i:i+batch_size]
        y_batch = y_tr[i:i+batch_size]
        params = opt.step(lambda p: cost(p, X_batch, y_batch), params)
    train_cost = cost(params, X_tr, y_tr)
    losses.append(float(train_cost))
    if epoch % 10 == 0:
        print(f"Epoch {epoch}: cost = {train_cost:.4f}")

# Evaluate
probs = np.array([qnn_circuit(x, params) for x in X_te])
preds = (probs > 0).astype(int)
auc = roc_auc_score(y_te, probs)
print(f"QNN AUC: {auc:.4f}")
print(classification_report(y_te, preds))

with open(BASE / "qnn_result.json", "w") as f:
    json.dump({"auc": auc, "losses": losses}, f, indent=2)
print("Saved to qnn_result.json")
