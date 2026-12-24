from scipy.stats import chisquare
import math

def monitor_quality(bits):
    total = len(bits)

    if total == 0:
        return {"Status": "No Data"}

    zeros = bits.count("0")
    ones = bits.count("1")

    p0 = zeros / total
    p1 = ones / total

    entropy = 0

    if p0 > 0:
        entropy -= p0 * math.log2(p0)

    if p1 > 0:
        entropy -= p1 * math.log2(p1)

    _, p_value = chisquare(
        [zeros, ones],
        [total / 2, total / 2]
    )

    if p_value < 0.01:
        status = "Potential Bias Detected"
    elif p_value < 0.05:
        status = "Warning"
    else:
        status = "Good"

    return {
        "Status": status,
        "Total Bits": total,
        "Zeros": zeros,
        "Ones": ones,
        "Entropy": round(entropy, 4),
        "P Value": round(p_value, 6)
    }


if __name__ == "__main__":
    from qrng_circuit import generate_quantum_bits

    bits = generate_quantum_bits(1000)

    print("QUANTUM RANDOMNESS QUALITY REPORT")
    print("---------------------------------")

    report = monitor_quality(bits)

    for key, value in report.items():
        print(key, ":", value)
        