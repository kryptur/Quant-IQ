#!/usr/bin/env python3
"""QPU Stage 7 – Error mitigation demo (Mitiq‑style ZNE)."""

import pennylane as qml
from pennylane import numpy as np
import json
from pathlib import Path

BASE = Path("/home/rrmr/Desktop/RRMR/BProjects/BorelSIgmaInc/Projects/Research Projects/Kryptur/QuantIQ")

# Ideal circuit
dev_ideal = qml.device("default.mixed", wires=2)
@qml.qnode(dev_ideal)
def ideal_circuit():
    qml.Hadamard(wires=0)
    qml.CNOT(wires=[0, 1])
    return qml.expval(qml.PauliZ(0) @ qml.PauliZ(1))

ideal_val = float(ideal_circuit())
print(f"Ideal expectation: {ideal_val:.4f}")

# Noisy circuit (simulate depolarising noise)
noise_strengths = [0.0, 0.05, 0.10, 0.15]
noisy_vals = []
for noise in noise_strengths:
    dev_noisy = qml.device("default.mixed", wires=2)
    @qml.qnode(dev_noisy)
    def noisy_circuit():
        qml.Hadamard(wires=0)
        qml.CNOT(wires=[0, 1])
        qml.DepolarizingChannel(noise, wires=0)
        qml.DepolarizingChannel(noise, wires=1)
        return qml.expval(qml.PauliZ(0) @ qml.PauliZ(1))
    val = float(noisy_circuit())
    noisy_vals.append(val)
    print(f"Noise={noise}: expectation={val:.4f}")

# Zero‑noise extrapolation (linear fit)
coeffs = np.polyfit(noise_strengths, noisy_vals, 1)
mitigated = float(coeffs[1])  # intercept at noise=0
print(f"Mitigated (ZNE) expectation: {mitigated:.4f}")
print(f"Improvement: |ideal - mitigated| = {abs(ideal_val - mitigated):.4f}, |ideal - noisy| = {abs(ideal_val - noisy_vals[-1]):.4f}")

with open(BASE / "error_mitigation_result.json", "w") as f:
    json.dump({
        "ideal": ideal_val,
        "noisy_at_0.15": noisy_vals[-1],
        "mitigated_zne": mitigated,
        "improvement": abs(ideal_val - mitigated) - abs(ideal_val - noisy_vals[-1])
    }, f, indent=2)
print("Saved to error_mitigation_result.json")
