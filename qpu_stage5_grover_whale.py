#!/usr/bin/env python3
"""QPU Stage 5 – Grover's search for a 'whale' lead (simulated)."""

import pennylane as qml
from pennylane import numpy as np
import json, time
from pathlib import Path

BASE = Path("/home/rrmr/Desktop/RRMR/BProjects/BorelSIgmaInc/Projects/Research Projects/Kryptur/QuantIQ")

n = 8                          # 256 candidates
target = 182                   # the "whale" lead index
dev = qml.device("default.qubit", wires=n)

# Oracle: flips the phase of the target state
def oracle():
    # Convert target to a binary string, apply X gates where bit=0, then controlled‑Z
    target_bin = format(target, f'0{n}b')
    for i, bit in enumerate(target_bin):
        if bit == '0':
            qml.PauliX(wires=i)
    qml.ctrl(qml.PauliZ, control=tuple(range(n-1)))(wires=n-1)
    for i, bit in enumerate(target_bin):
        if bit == '0':
            qml.PauliX(wires=i)

# Diffusion operator
def diffusion():
    for i in range(n):
        qml.Hadamard(wires=i)
        qml.PauliX(wires=i)
    qml.ctrl(qml.PauliZ, control=tuple(range(n-1)))(wires=n-1)
    for i in range(n):
        qml.PauliX(wires=i)
        qml.Hadamard(wires=i)

@qml.qnode(dev)
def grover_circuit(iterations):
    for i in range(n):
        qml.Hadamard(wires=i)
    for _ in range(iterations):
        oracle()
        diffusion()
    return qml.probs(wires=range(n))

# Optimal iterations: ⌊π/4 * √N⌋ ≈ 12 for N=256
optimal_iters = int(np.floor(np.pi/4 * np.sqrt(2**n)))
print(f"Running Grover with {optimal_iters} iterations (optimal for N=256)...")
t0 = time.time()
probs = grover_circuit(optimal_iters)
t1 = time.time()

found_idx = int(np.argmax(probs))
success = found_idx == target
print(f"Target: {target}, Found: {found_idx}, Probability: {probs[target]:.4f}, Success: {success}")
print(f"Grover time: {t1-t0:.3f}s")

# Classical simulation: scan all N entries
t0 = time.time()
classical_probs = np.zeros(2**n)
classical_probs[target] = 1.0
t1 = time.time()
print(f"Classical scan would require ~{2**n} steps, quantum used ~√N = {int(np.sqrt(2**n))} queries.")

with open(BASE / "grover_whale_result.json", "w") as f:
    json.dump({"target": target, "found": found_idx, "prob": float(probs[target]), "success": success, "iterations": optimal_iters, "time_s": t1-t0}, f, indent=2)
print("Saved to grover_whale_result.json")
