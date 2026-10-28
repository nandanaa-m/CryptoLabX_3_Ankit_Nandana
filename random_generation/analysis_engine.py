import math
from collections import Counter
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

FILENAME = "sample_windows_cng.bin"


def load_file(filepath: str) -> bytes:
    with open(filepath, "rb") as f:
        data = f.read()
    print(f"[+] Loaded '{filepath}': {len(data)} bytes ({len(data) / (1024*1024):.2f} MB)")
    return data


def run_full_analysis(data: bytes):
    n = len(data)
    arr = np.frombuffer(data, dtype=np.uint8)

    # 1. Byte Frequency Distribution & Chi-Square Test
    byte_counts = np.bincount(arr, minlength=256)
    expected_freq = n / 256.0
    chi2_stat, chi2_p = stats.chisquare(byte_counts, f_exp=[expected_freq] * 256)

    # 2. Shannon Entropy (Theoretical max = 8.0 bits/byte)
    probs = byte_counts / n
    entropy = -sum(p * math.log2(p) for p in probs if p > 0)

    # 3. Bit Distribution (Monobit balance)
    bits = np.unpackbits(arr)
    total_bits = len(bits)
    ones_count = int(np.sum(bits))
    zeros_count = total_bits - ones_count
    one_ratio = (ones_count / total_bits) * 100

    # 4. Lag-1 Serial Correlation
    x = arr[:-1].astype(np.float64)
    y = arr[1:].astype(np.float64)
    r_corr = np.corrcoef(x, y)[0, 1]

    # 5. Wald-Wolfowitz Bit Runs Test
    runs = 1 + np.sum(bits[:-1] != bits[1:])
    n0, n1 = float(zeros_count), float(ones_count)
    mean_runs = ((2.0 * n0 * n1) / total_bits) + 1.0
    var_runs = (2.0 * n0 * n1 * (2.0 * n0 * n1 - total_bits)) / (
        (total_bits**2) * (total_bits - 1.0)
    )
    z_runs = (runs - mean_runs) / math.sqrt(var_runs)
    p_runs = 2.0 * (1.0 - stats.norm.cdf(abs(z_runs)))

    # 6. Duplicate 4-byte Sequence Check (N-gram collisions)
    # Check 64k non-overlapping 4-byte words
    sample_len = min(n, 262144)
    chunks = [data[i : i + 4] for i in range(0, sample_len, 4)]
    ngram_counts = Counter(chunks)
    duplicate_4grams = sum(c - 1 for c in ngram_counts.values() if c > 1)

    # Print Results Table
    print("\n" + "=" * 60)
    print("      STATISTICAL ANALYSIS RESULTS: WINDOWS CNG")
    print("=" * 60)
    print(f"{'Metric / Test':<32} | {'Observed Value':<18} | {'Ideal Value'}")
    print("-" * 60)
    print(f"{'Total Bytes Analyzed':<32} | {n:<18} | 1,048,576 B")
    print(f"{'Shannon Entropy':<32} | {entropy:.6f} bits/B  | 8.000000 bits/B")
    print(f"{'Bit Distribution (% 1s)':<32} | {one_ratio:.4f}%          | 50.0000%")
    print(f"{'Serial Correlation (Lag 1)':<32} | {r_corr:.6f}          | ~0.000000")
    print(f"{'Chi-Square Stat (df=255)':<32} | {chi2_stat:.2f}            | ~255.0")
    print(f"{'Chi-Square p-value':<32} | {chi2_p:.4f}            | > 0.01 (Pass)")
    print(f"{'Runs Test Z-score':<32} | {z_runs:.4f}            | |Z| < 1.96")
    print(f"{'Runs Test p-value':<32} | {p_runs:.4f}            | > 0.05 (Pass)")
    print(f"{'Duplicate 4-byte blocks':<32} | {duplicate_4grams:<18} | 0")
    print("=" * 60)

    # 7. Generate Byte Frequency Histogram Plot
    plt.figure(figsize=(10, 4))
    plt.bar(range(256), byte_counts, width=1.0, color="teal", edgecolor="none")
    plt.axhline(expected_freq, color="red", linestyle="--", label=f"Expected Mean ({expected_freq:.1f})")
    plt.title("Byte Frequency Distribution (Windows CNG)")
    plt.xlabel("Byte Value (0 - 255)")
    plt.ylabel("Frequency")
    plt.legend()
    plt.tight_layout()
    plt.savefig("windows_cng_byte_distribution.png", dpi=300)
    print("\n[+] Saved byte frequency plot to 'windows_cng_byte_distribution.png'")


if __name__ == "__main__":
    data = load_file(FILENAME)
    run_full_analysis(data)