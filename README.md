# CryptoLabX

## Overview

CryptoLabX is a modular cryptography and cryptanalysis toolkit developed as part of the **Cryptography Laboratory course (22CPP307)**. Built across the semester, this framework covers secure software analysis, classical cipher implementations and statistical cryptanalysis, modern block-cipher side-channel attacks, number-theoretic primitives, and randomness/PRNG security evaluations.

## Team Members

* Ankit Verma (2024UCP1794)
* Nandana Manoj (2024UCP1909)

## Lab Assignments

1. Build Your CryptoLabX Toolkit
2. Installation and Setup of SAST Tool
3. Implementation and SAST Vulnerability Analysis
4. Cryptanalysis of Shift Cipher using Brute Force, Dictionary Scoring, and Chi-Square Analysis
5. Monoalphabetic Substitution Cipher and its Cryptanalysis
6. Cryptanalysis of Vigenère Cipher using Kasiski Method and Frequency Analysis
7. Implementation of Playfair Cipher — Encryption and Decryption
8. Padding Oracle Attack
9. Prime Generation using Miller–Rabin Primality Test
10. Evaluating OS Random Number Generators (CSPRNGs)
11. MT19937 Stream Cipher and Predictable Token Attack

## Folder Structure

```text
CryptoLabX/
│
├── analysis/               # File and frequency analysis tools
├── attacks/                # Cryptanalysis & exploitation modules (Padding Oracle, etc.)
├── classical/              # Classical cipher implementations (Shift, Monoalphabetic, Vigenère, Playfair)
├── datasets/               # Sample text files and documentation
├── docs/                   # Project documentation and SAST reports
├── kasiski_analysis/       # Vigenère cipher breaking using Kasiski & Frequency Analysis
├── math/                   # Mathematical & number-theoretic utilities
├── modern/                 # Modern cryptographic algorithms
├── mt19937_stream_cipher/  # MT19937 stream cipher & predictable token attack
├── outputs/                # Generated execution logs and output files
├── random_generation/      # Miller–Rabin prime generation & OS RNG evaluation
├── secure_application/     # Shift cipher attack, SAST-tested code, and application modules
├── testdata/               # Sample datasets for testing algorithms
├── tests/                  # Unit tests
├── utils/                  # Helper functions
├── .gitignore              # Ignored files
├── README.md               # Project documentation
├── main.py                 # Main Python application
└── requirements.txt        # Python dependencies
```

## Current Features

* **Project Infrastructure & Security Auditing:**
  * Modular CLI architecture, text sanitization, and automated execution logging.
  * Static Application Security Testing (SAST) integration and vulnerability remediation workflows.

* **Classical Ciphers & Cryptanalysis:**
  * **Shift Cipher:** Automated breaking via Brute Force, Dictionary Scoring, and $\chi^2$ (Chi-Square) statistical analysis.
  * **Monoalphabetic Substitution Cipher:** Encryption/decryption and automated cryptanalysis using frequency and pattern matching.
  * **Vigenère Cipher:** Key-length estimation via Kasiski Examination paired with Chi-Squared frequency analysis.
  * **Playfair Cipher:** Digraph-based matrix encryption and decryption.

* **Modern Cryptographic Attacks:**
  * **Padding Oracle Attack:** Side-channel decryption exploiting PKCS#7 padding validation leaks in CBC mode.

* **Number Theory & Randomness Evaluation:**
  * **Miller–Rabin Primality Test:** Probabilistic large prime generation for asymmetric cryptography.
  * **OS RNG Evaluation:** Statistical entropy and unpredictability testing of operating-system random number generators.
  * **MT19937 Cryptanalysis:** State recovery and predictable token attack against Mersenne Twister (`MT19937`) used as a stream cipher/token generator.

## Technologies & Tools Used

* **Python 3:** Core framework, modern attacks, Miller–Rabin, RNG evaluation, and CLI orchestration.
* **C++:** High-performance cryptanalysis modules (Monoalphabetic Substitution, Kasiski Examination).
* **SAST Tools:** Static code analysis for identifying cryptographic and application vulnerabilities.
* **Git & GitHub:** Version control, collaborative workflows, and repository management.
* **VS Code:** Primary IDE for development and debugging.