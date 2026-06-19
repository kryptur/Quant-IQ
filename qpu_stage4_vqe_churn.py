#!/usr/bin/env python3
"""QPU Stage 4 – VQE for churn prediction (simulated)."""

import pennylane as qml
from pennylane import numpy as np
import json
from pathlib import Path

BASE = Path("/home/rrmr/Desktop/RRMR/BProjects/BorelSIgmaInc/Projects/Research Projects/Kryptur/QuantIQ")

n_qubits = 4
dev = qml.device("default.qubit", wires=n_qubits)

# Simulated churn indicators → Ising Hamiltonian
h_vals = np.array([0.5, -0.3, 0.8, -0.6])  # local fields
J_vals = np.array([[0, 0.2, -0.1, 0],
                   [0, 0, 0.3, -0.2],
                   [0, 0, 0, 0.4],
                   [0, 0, 0, 0]])  # couplings

coeffs = list(h_vals)
obs = [qml.PauliZ(i) for i in range(n_qubits)]
for i in range(n_qubits):
    for j in range(i+1, n_qubits):
        if J_vals[i, j] != 0:
            coeffs.append(J_vals[i, j])
            obs.append(qml.PauliZ(i) @ qml.PauliZ(j))

H = qml.Hamiltonian(coeffs, obs)

# VQE ansatz
@qml.qnode(dev)
def vqe_circuit(params):
    for i in range(n_qubits):
        qml.RY(params[i], wires=i)
    for i in range(n_qubits - 1):
        qml.CNOT(wires=[i, i+1])
    for i in range(n_qubits):
        qml.RY(params[i + n_qubits], wires=i)
    return qml.expval(H)

# Optimise
params = np.random.rand(2 * n_qubits, requires_grad=True)
opt = qml.AdamOptimizer(stepsize=0.1)
energies = []
for step in range(40):
    params = opt.step(vqe_circuit, params)
    e = vqe_circuit(params)
    energies.append(float(e))
    if step % 10 == 0:
        print(f"Step {step}: energy = {e:.4f}")

ground_energy = energies[-1]
print(f"Ground state energy (churn risk): {ground_energy:.4f}")

# Measure risk probabilities
@qml.qnode(dev)
def measure_circuit(params):
    for i in range(n_qubits):
        qml.RY(params[i], wires=i)
    for i in range(n_qubits - 1):
        qml.CNOT(wires=[i, i+1])
    for i in range(n_qubits):
        qml.RY(params[i + n_qubits], wires=i)
    return [qml.expval(qml.PauliZ(i)) for i in range(n_qubits)]

risk_scores = measure_circuit(params)
print("Customer churn risk scores (‑1 = high risk, +1 = safe):", [round(float(s), 3) for s in risk_scores])

# Save
result = {"ground_energy": ground_energy, "risk_scores": [float(s) for s in risk_scores], "energies": energies}
with open(BASE / "vqe_churn_result.json", "w") as f:
    json.dump(result, f, indent=2)
print("Saved to vqe_churn_result.json")
