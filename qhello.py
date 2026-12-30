from qiskit import QuantumCircuit
from qiskit.visualization import plot_histogram
from qiskit_aer import AerSimulator
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
from qiskit.primitives import BackendSamplerV2
import matplotlib.pyplot as plt

# 1. Build the Bell circuit
bell = QuantumCircuit(20)
bell.h(0)          # qubit 0 into superposition
bell.cx(0, 1)  
bell.cx(1,2)    # CNOT: entangles qubit 1 with qubit 0
bell.measure_all() # measure all qubits
print(bell.draw())

# 2. Helper: run a circuit and return counts
def run_circuit_and_get_counts(circuit, backend, shots):
    pm = generate_preset_pass_manager(backend=backend, optimization_level=1)
    isa_circuit = pm.run(circuit)
    sampler = BackendSamplerV2(backend=backend)
    job = sampler.run([isa_circuit], shots=shots)
    result = job.result()
    return result[0].data.meas.get_counts()

# 3. Run on the local simulator (free, no token)
backend = AerSimulator()
counts = run_circuit_and_get_counts(bell, backend, shots=100)
print(counts)
# output {'11': 509, '00': 491}