
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, ReadoutError


def generate_noisy_bits(number_of_bits=1000):
    # Define measurement errors
    readout_error = ReadoutError([
        [0.98, 0.02],
        [0.15, 0.85]
    ])

    noise_model = NoiseModel()
    noise_model.add_all_qubit_readout_error(readout_error)

    simulator = AerSimulator(noise_model=noise_model)

    # Generate bits in batches of 10 qubits
    circuit = QuantumCircuit(10, 10)
    circuit.h(range(10))
    circuit.measure(range(10), range(10))

    compiled = transpile(circuit, simulator)

    shots = (number_of_bits + 9) // 10

    result = simulator.run(
        compiled,
        shots=shots
    ).result()

    counts = result.get_counts()

    bits = ""
    for bitstring, count in counts.items():
        bits += bitstring.replace(" ", "")[::-1] * count

    return bits[:number_of_bits]


if __name__ == "__main__":
    noisy_bits = generate_noisy_bits(1000)

    print("QUANTUM NOISE SIMULATION")
    print("------------------------")
    print("Total bits:", len(noisy_bits))
    print("Number of 0s:", noisy_bits.count("0"))
    print("Number of 1s:", noisy_bits.count("1"))
    print("Zero percentage:",
          round(noisy_bits.count("0") / len(noisy_bits) * 100, 2))
    print("One percentage:",
          round(noisy_bits.count("1") / len(noisy_bits) * 100, 2))
