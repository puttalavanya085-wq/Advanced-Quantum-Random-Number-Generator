
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Create a 2-qubit circuit
circuit = QuantumCircuit(2, 2)

# Create superposition
circuit.h(0)

# Create entanglement
circuit.cx(0, 1)

# Measure qubits
circuit.measure([0, 1], [0, 1])

# Run simulator
simulator = AerSimulator()
compiled = transpile(circuit, simulator)

result = simulator.run(
    compiled,
    shots=1024
).result()

counts = result.get_counts()

# Display results
print("QUANTUM ENTANGLEMENT - BELL STATE")
print("---------------------------------")
print("Measurement results:", counts)

print("\nQuantum Circuit:")
print(circuit.draw(output="text"))
