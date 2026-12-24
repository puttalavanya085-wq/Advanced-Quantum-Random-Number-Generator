
import math
import matplotlib.pyplot as plt
from scipy.stats import chisquare


def analyze_bits(bits):
    total = len(bits)

    if total == 0:
        raise ValueError("No bits available for analysis.")

    zeros = bits.count("0")
    ones = bits.count("1")

    zero_percentage = (zeros / total) * 100
    one_percentage = (ones / total) * 100

    p0 = zeros / total
    p1 = ones / total

    entropy = 0

    if p0 > 0:
        entropy -= p0 * math.log2(p0)

    if p1 > 0:
        entropy -= p1 * math.log2(p1)

    expected = [total / 2, total / 2]
    chi_square, p_value = chisquare([zeros, ones], expected)

    return {
        "Total Bits": total,
        "Zeros": zeros,
        "Ones": ones,
        "Zero Percentage": round(zero_percentage, 2),
        "One Percentage": round(one_percentage, 2),
        "Entropy": round(entropy, 4),
        "Chi Square": round(chi_square, 4),
        "P Value": round(p_value, 4)
    }


def compare_ideal_and_noisy(ideal_bits, noisy_bits):

    ideal_results = analyze_bits(ideal_bits)
    noisy_results = analyze_bits(noisy_bits)

    print("\nQUANTUM RESILIENCE REPORT")
    print("=========================")

    print("\nIdeal Quantum Output")
    for key, value in ideal_results.items():
        print(key, ":", value)

    print("\nNoisy Quantum Output")
    for key, value in noisy_results.items():
        print(key, ":", value)

    print("\nEntropy Difference:",
          round(
              ideal_results["Entropy"] - noisy_results["Entropy"],
              4
          ))


def plot_resilience(ideal_bits, noisy_bits):

    methods = ["Ideal", "Noisy"]

    zeros = [
        ideal_bits.count("0"),
        noisy_bits.count("0")
    ]

    ones = [
        ideal_bits.count("1"),
        noisy_bits.count("1")
    ]

    plt.bar(methods, zeros, label="Zeros")
    plt.bar(methods, ones, bottom=zeros, label="Ones")

    plt.title("Quantum Resilience Comparison")
    plt.ylabel("Number of Bits")
    plt.legend()
    plt.tight_layout()
    st.pyplot(plt.gcf())
    plt.close()


if __name__ == "__main__":

    from qrng_circuit import generate_quantum_bits
    from noise_simulation import generate_noisy_bits

    # Generate ideal and noisy quantum bits
    ideal = generate_quantum_bits(1000)
    noisy = generate_noisy_bits(1000)

    # Display statistical analysis
    print("\nSTATISTICAL ANALYSIS")
    print("--------------------")

    results = analyze_bits(ideal)

    for key, value in results.items():
        print(key, ":", value)

    # Compare ideal and noisy results
    compare_ideal_and_noisy(ideal, noisy)

    # Display comparison graph
    plot_resilience(ideal, noisy)
