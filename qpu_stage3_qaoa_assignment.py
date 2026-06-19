#!/usr/bin/env python3
"""QPU Stage 3 – QAOA for sales rep assignment (simulated)."""

import numpy as np
from scipy.optimize import minimize
import pennylane as qml
from pennylane import numpy as pnp

# Simple scenario: 4 reps, 4 leads, binary assignment (match=1)
n_reps = 4
n_leads = 4
n_qubits = n_reps * n_leads  # 16 qubits

# Random compatibility scores (rep, lead)
np.random.seed(42)
scores = np.random.rand(n_reps, n_leads)

# Build Ising Hamiltonian for assignment (simplified)
def build_cost_hamiltonian(scores):
    coeffs = []
    obs = []
    for i in range(n_reps):
        for j in range(n_leads):
            coeffs.append(-scores[i, j])
            obs.append(qml.PauliZ(i * n_leads + j))
    # Add penalty: each rep assigned to exactly one lead
    for i in range(n_reps):
        for j1 in range(n_leads):
            for j2 in range(j1+1, n_leads):
                coeffs.append(2.0)
                obs.append(qml.PauliZ(i * n_leads + j1) @ qml.PauliZ(i * n_leads + j2))
    # Each lead assigned to exactly one rep
    for j in range(n_leads):
        for i1 in range(n_reps):
            for i2 in range(i1+1, n_reps):
                coeffs.append(2.0)
                obs.append(qml.PauliZ(i1 * n_leads + j) @ qml.PauliZ(i2 * n_leads + j))
    return qml.Hamiltonian(coeffs, obs)

H = build_cost_hamiltonian(scores)

# QAOA circuit
dev = qml.device("default.qubit", wires=n_qubits)

@qml.qnode(dev)
def qaoa_circuit(params):
    gamma, beta = params[:2], params[2:]
    for i in range(n_qubits):
        qml.Hadamard(wires=i)
    for p in range(2):  # p=2 layers
        # Cost unitary
        for coeff, ob in zip(H.coeffs, H.ops):
            qml.templates.ApproxTimeEvolution(ob, coeff * gamma[p], 1)
        # Mixer
        for i in range(n_qubits):
            qml.RX(2 * beta[p], wires=i)
    return qml.expval(H)

# Optimise
print("Optimising QAOA parameters...")
params = pnp.random.rand(4, requires_grad=True)
opt = qml.AdamOptimizer(stepsize=0.1)
for step in range(30):
    params = opt.step(qaoa_circuit, params)
    if step % 10 == 0:
        print(f"Step {step}: cost = {qaoa_circuit(params):.3f}")

# Sample final state
@qml.qnode(dev)
def sample_circuit(params):
    for i in range(n_qubits):
        qml.Hadamard(wires=i)
    for p in range(2):
        gamma, beta = params[p], params[p+2]
        for coeff, ob in zip(H.coeffs, H.ops):
            qml.templates.ApproxTimeEvolution(ob, coeff * gamma, 1)
        for i in range(n_qubits):
            qml.RX(2 * beta, wires=i)
    return qml.probs(wires=range(n_qubits))

probs = sample_circuit(params)
best_bitstring = np.argmax(probs)
assignment = np.binary_repr(best_bitstring, width=n_qubits)
print(f"Best assignment bitstring: {assignment}")

# Decode to rep‑lead pairs
pairs = []
for i in range(n_reps):
    for j in range(n_leads):
        if assignment[i * n_leads + j] == '1':
            pairs.append((i, j, scores[i, j]))
print("Optimal assignment (rep, lead, score):", pairs)
print("Total score:", sum(s for _, _, s in pairs))
