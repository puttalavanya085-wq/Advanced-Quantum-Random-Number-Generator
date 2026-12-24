
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator


def generate_quantum_bits(number_of_bits=1000):
    simulator = AerSimulator()
    all_bits = ""

    # Generate bits in batches of 10 qubits
    while len(all_bits) < number_of_bits:
        circuit = QuantumCircuit(10, 10)

        circuit.h(range(10))
        circuit.measure(range(10), range(10))

        compiled = transpile(circuit, simulator)
        result = simulator.run(compiled, shots=1).result()

        counts = result.get_counts()
        bits = list(counts.keys())[0].replace(" ", "")

        all_bits += bits[::-1]

    return all_bits[:number_of_bits]


if __name__ == "__main__":
    bits = generate_quantum_bits(1000)

    print("Quantum Random Number Generator")
    print("--------------------------------")
    print("Generated bits:", bits[:100])
    print("Total bits:", len(bits))
    print("Number of 0s:", bits.count("0"))
    print("Number of 1s:", bits.count("1"))

def show_quantum_circuit():
    from qiskit import QuantumCircuit

    circuit = QuantumCircuit(3, 3)

    # Apply Hadamard gates
    circuit.h(0)
    circuit.h(1)
    circuit.h(2)

    # Measure qubits
    circuit.measure([0, 1, 2], [0, 1, 2])

    print("\nQUANTUM CIRCUIT")
    print("----------------")
    print(circuit.draw(output="text"))
show_quantum_circuit()