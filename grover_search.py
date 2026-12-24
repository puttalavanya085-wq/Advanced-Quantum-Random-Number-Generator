
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Create a 2-qubit circuit
circuit = QuantumCircuit(2, 2)

# Step 1: Create superposition
circuit.h([0, 1])

# Step 2: Oracle - mark state 11
circuit.cz(0, 1)

# Step 3: Diffusion operator
circuit.h([0, 1])
circuit.x([0, 1])

circuit.h(1)
circuit.cx(0, 1)
circuit.h(1)

circuit.x([0, 1])
circuit.h([0, 1])

# Step 4: Measure
circuit.measure([0, 1], [0, 1])

# Run simulation
simulator = AerSimulator()
compiled = transpile(circuit, simulator)

result = simulator.run(
    compiled,
    shots=1024
).result()

counts = result.get_counts()

print("GROVER'S SEARCH ALGORITHM")
print("-------------------------")
print("Search results:", counts)
print("Marked item: 11")
print("Marked item count:", counts.get("11", 0))

print("\nQuantum Circuit:")
print(circuit.draw(output="text"))
