from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt

# Prepare a three-qubit GHZ state: (|000> + |111>) / sqrt(2)
qc = QuantumCircuit(3, 3)
qc.h(0)          # Create superposition on qubit 0
qc.cx(0, 1)      # Entangle qubit 0 with qubit 1
qc.cx(0, 2)      # Entangle qubit 0 with qubit 2
qc.measure([0, 1, 2], [0, 1, 2])

print(qc.draw())

simulator = AerSimulator()
compiled = transpile(qc, simulator)
result = simulator.run(compiled, shots=2048).result()
counts = result.get_counts(compiled)
print("Measurement counts:", counts)

plt.bar(counts.keys(), counts.values())
plt.xlabel("Measured bitstring")
plt.ylabel("Count")
plt.title("3-Qubit GHZ Measurement Counts")
plt.tight_layout()
plt.savefig("ghz_histogram.png", dpi=200)
plt.show()
