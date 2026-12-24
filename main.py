
import matplotlib.pyplot as plt

from qrng_circuit import generate_quantum_bits
from noise_simulation import generate_noisy_bits
from classical_comparison import generate_classical_bits


# Generate random bit sequences
quantum = generate_quantum_bits(1000)
classical = generate_classical_bits(1000)
noisy = generate_noisy_bits(1000)


# Count zeros and ones
methods = ["Quantum Simulator", "Classical", "Noisy Simulator"]

zeros = [
    quantum.count("0"),
    classical.count("0"),
    noisy.count("0")
]

ones = [
    quantum.count("1"),
    classical.count("1"),
    noisy.count("1")
]


# Create comparison graph
plt.bar(methods, zeros, label="Zeros")
plt.bar(methods, ones, bottom=zeros, label="Ones")

plt.title("Random Bit Distribution Comparison")
plt.ylabel("Number of Bits")
plt.legend()
plt.tight_layout()

plt.show()

import pandas as pd
from datetime import datetime

# Save experiment results
results = {
    "Date": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
    "Quantum Zeros": [quantum.count("0")],
    "Quantum Ones": [quantum.count("1")],
    "Classical Zeros": [classical.count("0")],
    "Classical Ones": [classical.count("1")],
    "Noisy Zeros": [noisy.count("0")],
    "Noisy Ones": [noisy.count("1")]
}

df = pd.DataFrame(results)

df.to_csv("experiment_results.csv", index=False)

print("Experiment results saved to experiment_results.csv")
