from qrng_circuit import generate_quantum_bits

def generate_random_number(number_of_bits=4):

    bits = generate_quantum_bits(number_of_bits)

    decimal_number = int(bits, 2)

    print("MULTI-BIT QUANTUM NUMBER GENERATOR")
    print("---------------------------------")
    print("Binary Bitstring:", bits)
    print("Decimal Number:", decimal_number)

    return decimal_number


if __name__ == "__main__":
    generate_random_number(4)