#!/usr/bin/env python3
"""QPU Stage 6 – Run a single 2‑qubit kernel evaluation on real IBM hardware (ibm_marrakesh)."""

from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler
from qiskit.circuit.library import ZZFeatureMap
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
import numpy as np, time, json
from pathlib import Path

BASE = Path("/home/rrmr/Desktop/RRMR/BProjects/BorelSIgmaInc/Projects/Research Projects/Kryptur/QuantIQ")

# 1. Connect
service = QiskitRuntimeService(name='qdit-ibm')
backend = service.backend('ibm_marrakesh')
print(f"Using {backend.name}, qubits={backend.num_qubits}, pending={backend.status().pending_jobs}")

# 2. Build a 2‑qubit ZZFeatureMap kernel circuit (same as our PennyLane design)
fm = ZZFeatureMap(feature_dimension=2, reps=2, entanglement='full')
x1 = [0.3, 0.7]  # random lead features
x2 = [0.8, 0.1]
qc = fm.assign_parameters(x1)
qc2 = fm.assign_parameters(x2).inverse()
qc.compose(qc2, inplace=True)
qc.measure_all()

# 3. Transpile for the real backend
pm = generate_preset_pass_manager(optimization_level=3, backend=backend)
isa_circuit = pm.run(qc)
print(f"Circuit depth: {isa_circuit.depth()}, CNOTs: {isa_circuit.count_ops().get('ecr', 0)}")

# 4. Run on real QPU (single job, minimal shots)
sampler = Sampler(mode=backend)
print("Submitting job to ibm_marrakesh...")
start = time.time()
job = sampler.run([isa_circuit], shots=1000)
print(f"Job submitted. Waiting...")
result = job.result()
elapsed = time.time() - start
print(f"Job completed in {elapsed:.1f}s")

# Extract probability of |00> (kernel value)
counts = result[0].data.meas.get_counts()
prob00 = counts.get('00', 0) / 1000
print(f"Real QPU |00> probability: {prob00:.4f}")

# 5. Simulate the same circuit for comparison
from qiskit_aer import AerSimulator
sim = AerSimulator()
isa_sim = pm.run(qc)  # same transpiled circuit, run on simulator
job_sim = sim.run(isa_sim, shots=10000)
counts_sim = job_sim.result().get_counts()
prob00_sim = counts_sim.get('00', 0) / 10000
print(f"Simulator |00> probability: {prob00_sim:.4f}")
fidelity = 1 - abs(prob00 - prob00_sim)
print(f"Fidelity: {fidelity:.4f}")

# 6. Save results
results = {
    "backend": "ibm_marrakesh",
    "qubits": backend.num_qubits,
    "circuit_depth": isa_circuit.depth(),
    "cnots": isa_circuit.count_ops().get('ecr', 0),
    "shots": 1000,
    "real_prob00": prob00,
    "sim_prob00": prob00_sim,
    "fidelity": fidelity,
    "elapsed_sec": elapsed
}
with open(BASE / "ibm_real_kernel_result.json", "w") as f:
    json.dump(results, f, indent=2)
print(f"Results saved to ibm_real_kernel_result.json")
