
import random
from qrng_circuit import generate_quantum_bits


def generate_classical_bits(number_of_bits=1000):
    return "".join(
        random.choice("01")
        for _ in range(number_of_bits)
    )


def show_statistics(name, bits):
    zeros = bits.count("0")
    ones = bits.count("1")

    print("\n", name)
    print("----------------------")
    print("Total bits:", len(bits))
    print("Zeros:", zeros)
    print("Ones:", ones)
    print("Zero percentage:", round(zeros / len(bits) * 100, 2))
    print("One percentage:", round(ones / len(bits) * 100, 2))


if __name__ == "__main__":
    quantum_bits = generate_quantum_bits(1000)
    classical_bits = generate_classical_bits(1000)

    show_statistics("SIMULATED QUANTUM RANDOMNESS", quantum_bits)
    show_statistics("CLASSICAL RANDOMNESS", classical_bits)
