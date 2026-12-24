
from qrng_circuit import generate_quantum_bits


def generate_token(bits_count=128):
    bits = generate_quantum_bits(bits_count)
    return hex(int(bits, 2))[2:].zfill((bits_count + 3) // 4)


def quantum_dice():
    while True:
        bits = generate_quantum_bits(3)
        number = int(bits, 2)

        if number < 6:
            return number + 1


def random_selection(items):
    if not items:
        return "No items available"

    bits = generate_quantum_bits(1)

    # Demonstration for two choices
    if len(items) == 2:
        index = int(bits, 2)
        return items[index]

    return "This demo currently supports two choices."


if __name__ == "__main__":
    print("INDUSTRY APPLICATIONS")
    print("---------------------")

    print("Random token:", generate_token())

    print("Random dice result:", quantum_dice())

    names = ["Option A", "Option B"]
    print("Random selection:", random_selection(names))
