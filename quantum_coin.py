
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

def quantum_coin_flip():

    circuit = QuantumCircuit(1, 1)

    circuit.h(0)
    circuit.measure(0, 0)

    simulator = AerSimulator()
    compiled = transpile(circuit, simulator)

    result = simulator.run(
        compiled, shots=1
    ).result()

    counts = result.get_counts()
    bit = list(counts.keys())[0]

    if bit == "0":
        outcome = "HEADS"
    else:
        outcome = "TAILS"

    print("QUANTUM COIN FLIP")
    print("Result:", outcome)

    return outcome
