from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

def quantum_coin_flip():

    circuit = QuantumCircuit(1, 1)

    circuit.h(0)
    circuit.measure(0, 0)

    simulator = AerSimulator()

    compiled = transpile(circuit, simulator)

    result = simulator.run(
        compiled, shots=1000
    ).result()

    counts = result.get_counts()

    print("QUANTUM COIN FLIP")
    print("-----------------")
    print("Results:", counts)

    print("\nQuantum Circuit:")
    print(circuit.draw(output="text"))


if __name__ == "__main__":
    quantum_coin_flip()