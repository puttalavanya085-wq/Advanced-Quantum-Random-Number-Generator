
# Advanced Quantum Random Number Generator

### With Quantum Resilience, Statistical Validation and Industry Applications

## About the Project
This project demonstrates quantum random number generation using Python, Qiskit and Qiskit Aer.

It generates binary sequences using Hadamard gates and quantum measurement. It also explores noise simulation, statistical validation, debiasing and quantum algorithms through an interactive Streamlit dashboard.

## Features
- Quantum random bit generation
- Multi-bit random number generation
- Quantum coin flip
- Quantum noise and readout error simulation
- Statistical analysis using Shannon entropy and Chi-square test
- Von Neumann debiasing
- Classical random number comparison
- Grover's search algorithm demonstration
- Bell-state entanglement demonstration
- Random token and dice demonstrations
- Randomness quality monitoring
- Interactive Streamlit dashboard
- Experiment history

## Technologies Used
- Python
- Qiskit
- Qiskit Aer
- NumPy
- SciPy
- Matplotlib
- Pandas
- Streamlit

## Project Structure
```text
internship-project/
│
├── main.py
├── qrng_circuit.py
├── random_generator.py
├── statistical_analysis.py
├── noise_simulation.py
├── debiasing.py
├── classical_comparison.py
├── industry_applications.py
├── dashboard.py
├── grover_search.py
├── entanglement.py
├── quality_monitor.py
├── quantum_coin.py
├── multi_bit_generator.py
├── experiment_history.csv
└── requirements.txt
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/puttalavanya085-wq/Advanced-Quantum-Random-Number-Generator.git
```

2. Open the project folder:
```bash
cd Advanced-Quantum-Random-Number-Generator
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Run the Dashboard
```bash
streamlit run dashboard.py
```

## Important Note
This project uses Qiskit Aer to simulate quantum circuits on a classical computer. It does not currently use a physical quantum processor or provide a physical quantum entropy source.

The statistical tests evaluate selected properties of the generated bit sequences; they do not prove true randomness or cryptographic security. Token generation is an educational demonstration, not production-grade cryptography.

## Future Enhancements
- Real quantum hardware integration
- Advanced randomness testing
- Improved noise handling
- Enhanced randomness quality monitoring

## Developed By
P. Lavanya

Computer Science and Engineering

Internship Project – 2026


## 📸 Project Screenshots

### 1. Quantum RNG Dashboard
![Quantum RNG](screenshots/quantum_rng.png)

### 2. Statistical Analysis
![Statistical Analysis](screenshots/statistical_analysis.png)

### 3. Noise and Resilience
![Noise and Resilience](screenshots/noise_resilience.png)

### 4. Quantum Coin Flip
![Quantum Coin Flip](screenshots/quantum_coin.png)

### 5. Multi-Bit Generator
![Multi-Bit Generator](screenshots/multi_bit.png)

### 6. Dashboard Overview
![Dashboard Overview](screenshots/dashboard.png)
