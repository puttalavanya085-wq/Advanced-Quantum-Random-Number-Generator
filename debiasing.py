
def von_neumann_debias(bits):
    output = ""

    for i in range(0, len(bits) - 1, 2):
        pair = bits[i:i+2]

        if pair == "01":
            output += "0"

        elif pair == "10":
            output += "1"

    return output


if __name__ == "__main__":
    from noise_simulation import generate_noisy_bits

    noisy_bits = generate_noisy_bits(1000)
    clean_bits = von_neumann_debias(noisy_bits)

    print("VON NEUMANN DEBIASING")
    print("---------------------")
    print("Original bits:", len(noisy_bits))
    print("Debiased bits:", len(clean_bits))
    print("Zeros:", clean_bits.count("0"))
    print("Ones:", clean_bits.count("1"))

    if clean_bits:
        print("Zero percentage:",
              round(clean_bits.count("0") / len(clean_bits) * 100, 2))
        print("One percentage:",
              round(clean_bits.count("1") / len(clean_bits) * 100, 2))
