import glob
import matplotlib.pyplot as plt
from Bio import SeqIO
import pandas as pd
import os


# -----------------------------
# Load FASTA sequence
# -----------------------------
def load_sequence(file_path):
    record = SeqIO.read(file_path, "fasta")
    return str(record.seq)


# -----------------------------
# Detect mutations
# -----------------------------
def detect_variants(reference, sample):
    variants = []

    min_length = min(len(reference), len(sample))

    for i in range(min_length):

        ref_base = reference[i]
        sample_base = sample[i]

        if ref_base != sample_base:

            variant = {
                "Position": i + 1,
                "Reference": ref_base,
                "Sample": sample_base,
                "Mutation": f"{ref_base}>{sample_base}"
            }

            variants.append(variant)

    return variants


# -----------------------------
# Save results
# -----------------------------
def save_variants(variants):

    os.makedirs("results", exist_ok=True)

    df = pd.DataFrame(variants)

    output_file = "results/variants.csv"

    df.to_csv(output_file, index=False)

    print(f"\nVariants saved to: {output_file}")

# -----------------------------
# Plot mutation positions
# -----------------------------
def plot_variants(variants):

    if len(variants) == 0:
        print("No variants to plot.")
        return

    positions = [v["Position"] for v in variants]

    plt.figure(figsize=(8, 3))

    plt.scatter(positions, [1]*len(positions))

    plt.yticks([])

    plt.xlabel("Genome Position")
    plt.title("Detected Mutation Positions")

    os.makedirs("results", exist_ok=True)

    plt.savefig("results/variant_plot.png")

    plt.show()

    print("\nVariant plot saved to results/variant_plot.png")

# -----------------------------
# Main pipeline
# -----------------------------
# -----------------------------
# Main pipeline
# -----------------------------
def run_pipeline():

    reference = load_sequence("data/reference.fasta")

    sample_files = glob.glob("data/sample*.fasta")

    all_variants = []

    for sample_file in sample_files:

        sample_name = os.path.basename(sample_file)

        sample_sequence = load_sequence(sample_file)

        print(f"\nProcessing: {sample_name}")

        variants = detect_variants(reference, sample_sequence)

        if len(variants) == 0:
            print("No variants detected.")

        else:
            for variant in variants:

                variant["SampleName"] = sample_name

                all_variants.append(variant)

                print(variant)

    save_variants(all_variants)

    plot_variants(all_variants)


# -----------------------------
# Execute
# -----------------------------
if __name__ == "__main__":
    run_pipeline()