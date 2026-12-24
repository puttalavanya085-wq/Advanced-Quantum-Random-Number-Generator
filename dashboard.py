
import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
import os
from datetime import datetime

from qrng_circuit import generate_quantum_bits
from noise_simulation import generate_noisy_bits
from statistical_analysis import analyze_bits
from debiasing import von_neumann_debias
from classical_comparison import generate_classical_bits
from industry_applications import generate_token, quantum_dice
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from quality_monitor import monitor_quality
from quantum_coin import quantum_coin_flip
from multi_bit_generator import generate_random_number
import matplotlib.pyplot as plt
# ---------------- HISTORY FUNCTION ----------------
st.set_page_config(
    page_title="Quantum RNG System",
    page_icon="⚛️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #F4F7FC;
}

.main-title {
    font-size: 34px;
    font-weight: bold;
    color: #142B4A;
    text-align: center;
}

.sub-title {
    font-size: 16px;
    color: #526780;
    text-align: center;
}

div[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #DCE5F0;
}

.stButton button {
    background-color: #174A7E;
    color: white;
    border-radius: 8px;
    border: none;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<p class="main-title">⚛️ Quantum Random Number Generator</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="sub-title">Quantum Resilience | Statistical Validation | Industry Applications</p>',
    unsafe_allow_html=True
)

st.divider()
def save_experiment(name, total_bits, zeros, ones, entropy="N/A"):

    columns = [
        "Date",
        "Experiment",
        "Total Bits",
        "Quantum Zeros",
        "Quantum Ones",
        "Noisy Zeros",
        "Noisy Ones",
        "Classical Zeros",
        "Classical Ones",
        "Debiased Bits",
        "Entropy"
    ]

    record = {column: "" for column in columns}
    record["Date"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    record["Experiment"] = name
    record["Total Bits"] = total_bits
    record["Entropy"] = entropy

    if "Noisy" in name:
        record["Noisy Zeros"] = zeros
        record["Noisy Ones"] = ones

    elif "Classical" in name:
        record["Classical Zeros"] = zeros
        record["Classical Ones"] = ones

    elif "Debiasing" in name:
        record["Debiased Bits"] = total_bits

    elif name in ["Grover Search", "Bell State Entanglement"]:
        pass

    else:
        record["Quantum Zeros"] = zeros
        record["Quantum Ones"] = ones

    file = "experiment_history.csv"

    df = pd.DataFrame([record], columns=columns)

    if os.path.exists(file):
        old_df = pd.read_csv(file)

        if list(old_df.columns) == columns:
            df = pd.concat([old_df, df], ignore_index=True)

    df.to_csv(file, index=False)
# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="Advanced Quantum Random Number Generator",
    page_icon="⚛️",
    layout="wide"
)

st.title("⚛️ Advanced Quantum Random Number Generator")

st.write(
    "Quantum randomness simulation, statistical validation, "
    "noise analysis and industry applications"
)

st.info(
    "Educational simulator: results are simulated quantum measurements, "
    "not physical quantum entropy."
)
st.sidebar.title("⚛️ Quantum RNG")
st.sidebar.markdown("---")

st.sidebar.subheader("Project Information")

st.sidebar.write("Quantum Random Number Generator")

st.sidebar.caption(
    "A quantum simulation project with statistical validation and resilience analysis."
)

st.sidebar.markdown("---")
st.sidebar.subheader("Developed By")
st.sidebar.write("P. Lavanya")
st.sidebar.write("Computer Science and Engineering")

st.subheader("📊 Project Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Quantum System", "Active", "Qiskit Aer")
col2.metric("Main Modules", "12", "Integrated")
col3.metric("Random Bits", "1000", "Per experiment")
col4.metric("Interface", "Streamlit", "Interactive")

st.divider()
tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8, tab9, tab10, tab11, tab12 = st.tabs([
    "Quantum RNG",
    "Statistical Analysis",
    "Noise & Resilience",
    "Debiasing",
    "Classical Comparison",
    "Grover Search",
    "Entanglement",
    "Industry Applications",
    "History",
    "Quality Monitor",
    "Quantum Coin Flip",
    "Multi-Bit Generator"
])


# ---------------- 1. QUANTUM RNG ----------------

with tab1:

    st.header("Quantum Random Number Generator")

    number = st.slider("Number of bits", 100, 5000, 1000, 100)

    if st.button("Generate Quantum Bits"):

        quantum = generate_quantum_bits(number)

        save_experiment(
            "Quantum RNG",
            len(quantum),
            quantum.count("0"),
            quantum.count("1")
        )

        st.success("Quantum bits generated and saved!")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Bits", len(quantum))
        col2.metric("Zeros", quantum.count("0"))
        col3.metric("Ones", quantum.count("1"))

        st.write("Generated Bit Sample")
        st.code(quantum[:100])

        st.download_button(
            "Download Quantum Bits",
            quantum,
            file_name="quantum_bits.txt"
        )


# ---------------- 2. STATISTICAL ANALYSIS ----------------

with tab2:

    st.header("Statistical Analysis")

    if st.button("Analyze Quantum Bits"):

        bits = generate_quantum_bits(1000)
        results = analyze_bits(bits)

        save_experiment(
            "Statistical Analysis",
            len(bits),
            bits.count("0"),
            bits.count("1"),
            results["Entropy"]
        )

        st.success("Analysis completed and saved!")

        for key, value in results.items():
            st.write(f"**{key}:** {value}")


        fig, ax = plt.subplots(figsize=(8, 4))

        ax.bar(["Zeros", "Ones"], [results["Zeros"], results["Ones"]])

        ax.set_title("Quantum Random Bit Distribution")
        ax.set_ylabel("Number of Bits")

        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

# ---------------- 3. NOISE AND RESILIENCE ----------------

with tab3:

    st.header("Quantum Noise and Resilience")

    if st.button("Run Noise Experiment"):

        ideal = generate_quantum_bits(1000)
        noisy = generate_noisy_bits(1000)

        ideal_results = analyze_bits(ideal)
        noisy_results = analyze_bits(noisy)

        save_experiment(
            "Ideal Quantum",
            len(ideal),
            ideal.count("0"),
            ideal.count("1"),
            ideal_results["Entropy"]
        )

        save_experiment(
            "Noisy Quantum",
            len(noisy),
            noisy.count("0"),
            noisy.count("1"),
            noisy_results["Entropy"]
        )

        st.success("Noise experiment saved!")

        st.subheader("Ideal Output")
        st.write(ideal_results)

        st.subheader("Noisy Output")
        st.write(noisy_results)

        st.write(
            "Entropy Difference:",
            round(
                ideal_results["Entropy"] - noisy_results["Entropy"],
                4
            )
        )

        fig, ax = plt.subplots()

        methods = ["Ideal", "Noisy"]
        zeros = [ideal.count("0"), noisy.count("0")]
        ones = [ideal.count("1"), noisy.count("1")]

        ax.bar(methods, zeros, label="Zeros")
        ax.bar(methods, ones, bottom=zeros, label="Ones")

        ax.set_title("Quantum Resilience Comparison")
        ax.set_ylabel("Number of Bits")
        ax.legend()

        st.pyplot(fig)
        plt.close(fig)


# ---------------- 4. DEBIASING ----------------

with tab4:

    st.header("Von Neumann Debiasing")

    if st.button("Run Debiasing"):

        noisy = generate_noisy_bits(1000)
        clean = von_neumann_debias(noisy)

        save_experiment(
            "Von Neumann Debiasing",
            len(clean),
            clean.count("0"),
            clean.count("1")
        )

        st.success("Debiasing experiment saved!")

        col1, col2 = st.columns(2)

        col1.metric("Original Bits", len(noisy))
        col2.metric("Debiased Bits", len(clean))

        if clean:

            st.write("Zeros:", clean.count("0"))
            st.write("Ones:", clean.count("1"))

            st.write(
                "Zero Percentage:",
                round(clean.count("0") / len(clean) * 100, 2)
            )

            st.write("Debiased Sample:")
            st.code(clean[:100])

        else:
            st.warning("No bits remained after debiasing.")


# ---------------- 5. CLASSICAL COMPARISON ----------------

with tab5:

    st.header("Classical vs Quantum Randomness")

    if st.button("Compare Randomness"):

        quantum = generate_quantum_bits(1000)
        classical = generate_classical_bits(1000)

        quantum_results = analyze_bits(quantum)
        classical_results = analyze_bits(classical)

        save_experiment(
            "Quantum Comparison",
            len(quantum),
            quantum.count("0"),
            quantum.count("1"),
            quantum_results["Entropy"]
        )

        save_experiment(
            "Classical Comparison",
            len(classical),
            classical.count("0"),
            classical.count("1"),
            classical_results["Entropy"]
        )

        data = {
            "Method": ["Quantum Simulator", "Classical"],
            "Zeros": [
                quantum.count("0"),
                classical.count("0")
            ],
            "Ones": [
                quantum.count("1"),
                classical.count("1")
            ]
        }

        df = pd.DataFrame(data)

        st.success("Comparison saved!")

        st.dataframe(df, use_container_width=True)

        st.bar_chart(
            df.set_index("Method")[["Zeros", "Ones"]]
        )


# ---------------- 6. GROVER SEARCH ----------------

with tab6:

    st.header("Grover's Search Algorithm")

    if st.button("Run Grover Search"):

        circuit = QuantumCircuit(2, 2)

        circuit.h([0, 1])
        circuit.cz(0, 1)

        circuit.h([0, 1])
        circuit.x([0, 1])
        circuit.h(1)
        circuit.cx(0, 1)
        circuit.h(1)
        circuit.x([0, 1])
        circuit.h([0, 1])

        circuit.measure([0, 1], [0, 1])

        simulator = AerSimulator()
        compiled = transpile(circuit, simulator)

        result = simulator.run(
            compiled, shots=1024
        ).result()

        counts = result.get_counts()

        save_experiment(
            "Grover Search",
            1024,
            counts.get("00", 0) + counts.get("01", 0),
            counts.get("10", 0) + counts.get("11", 0)
        )

        st.success("Grover experiment saved!")

        st.write("Search Results:", counts)

        st.metric(
            "Target State 11",
            counts.get("11", 0)
        )

        st.code(circuit.draw(output="text"))


# ---------------- 7. ENTANGLEMENT ----------------

with tab7:

    st.header("Quantum Entanglement - Bell State")

    if st.button("Run Entanglement Experiment"):

        circuit = QuantumCircuit(2, 2)

        circuit.h(0)
        circuit.cx(0, 1)
        circuit.measure([0, 1], [0, 1])

        simulator = AerSimulator()
        compiled = transpile(circuit, simulator)

        result = simulator.run(
            compiled, shots=1024
        ).result()

        counts = result.get_counts()

        save_experiment(
            "Bell State Entanglement",
            1024,
            counts.get("00", 0),
            counts.get("11", 0)
        )

        st.success("Entanglement experiment saved!")

        st.write("Measurement Results:", counts)

        st.bar_chart(pd.Series(counts))

        st.code(circuit.draw(output="text"))


# ---------------- 8. INDUSTRY APPLICATIONS ----------------

with tab8:

    st.header("Industry Applications")

    st.subheader("Random Token Generation")

    if st.button("Generate Token"):

        token = generate_token(128)

        st.code(token)

        st.success("Token generated!")

        st.download_button(
            "Download Token",
            token,
            file_name="random_token.txt"
        )

        save_experiment(
            "Random Token Generation",
            128,
            0,
            0
        )

    st.divider()

    st.subheader("Quantum Dice")

    if st.button("Roll Quantum Dice"):

        dice = quantum_dice()

        st.success(f"Dice Result: {dice}")

        save_experiment(
            "Quantum Dice",
            3,
            0,
            0
        )


# ---------------- 9. EXPERIMENT HISTORY ----------------

with tab9:

    st.header("Experiment History")

    history_file = "experiment_history.csv"

    if os.path.exists(history_file):

        history_df = pd.read_csv(history_file)

        st.dataframe(
            history_df,
            use_container_width=True
        )

        st.metric(
            "Total Experiments",
            len(history_df)
        )

        st.download_button(
            "Download Experiment History",
            history_df.to_csv(index=False),
            file_name="experiment_history.csv",
            mime="text/csv"
        )

    else:

        st.info(
            "No experiments saved yet. "
            "Run an experiment to generate history."
        )
with tab10:
    st.header("Quantum Randomness Quality Monitor")

    st.write("Check the quality of generated quantum random bits.")

    if st.button("Check Randomness Quality"):

        bits = generate_quantum_bits(1000)

        report = monitor_quality(bits)

        st.subheader("Quality Report")

        st.metric("Total Bits", report["Total Bits"])
        st.metric("Zeros", report["Zeros"])
        st.metric("Ones", report["Ones"])
        st.metric("Entropy", report["Entropy"])
        st.metric("P Value", report["P Value"])

        st.success("Status: " + report["Status"]) if report["Status"] == "Good" else st.warning("Status: " + report["Status"])

        save_experiment(
            "Quality Monitoring",
            report["Total Bits"],
            report["Zeros"],
            report["Ones"],
            report["Entropy"]
        )
from quality_monitor import monitor_quality


with tab11:
    st.header("1-Qubit Quantum Coin Flip")

    if st.button("Flip Quantum Coin"):
        outcome = quantum_coin_flip()

        st.success("Quantum Coin Flip Completed!")

        if outcome == "HEADS":
            st.markdown("# 🪙 HEADS")
        else:
            st.markdown("# 🪙 TAILS")


with tab12:
    st.header("Multi-Bit Quantum Number Generator")

    number_of_bits = st.slider(
        "Select number of bits",
        min_value=2,
        max_value=16,
        value=4
    )

    if st.button("Generate Random Number"):

        bits, decimal_number = generate_random_number(number_of_bits)

        st.success("Quantum Random Number Generated!")

        col1, col2 = st.columns(2)

        col1.metric("Binary Number", bits)
        col2.metric("Decimal Number", decimal_number)


st.divider()

st.subheader("ℹ️ About This Project")

st.write("""
The Advanced Quantum Random Number Generator is an interactive
project developed using Python and Qiskit.

It demonstrates quantum random bit generation, noise simulation,
statistical validation, debiasing and quantum algorithms.

The system also provides quality monitoring and industry
application demonstrations through an interactive dashboard.
""")

col1, col2 = st.columns(2)

with col1:
    st.info("Technology: Python, Qiskit, Qiskit Aer")

with col2:
    st.info("Interface: Streamlit")