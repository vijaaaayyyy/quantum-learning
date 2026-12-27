# Quantum Learning

A personal learning journal for quantum computing and post-quantum cryptography.

I'm Vijay Peddinti (VJ), a second-year B.Tech CSE student at Amity University Bengaluru. I'm beginning to explore quantum software engineering and classical/post-quantum cryptography.

This repository documents my learning, planned experiments and progress. It is not original research, and no quantum projects are completed yet.

## Live learning notebook

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/12ZAGqIlBMY9W5NB-0oFf-Lh08cRxpU2v?usp=sharing)

[Open my live Google Colab notebook](https://colab.research.google.com/drive/12ZAGqIlBMY9W5NB-0oFf-Lh08cRxpU2v?usp=sharing) — a continuously updated workspace for notes, exercises and Qiskit experiments. Visitors can follow the same notebook as I make progress; access is managed in Google Drive.

[Learning log](learning-log.md) — milestones and progress recorded in this repository.

## Starting point

- [x] Ran my first single-qubit Hadamard circuit in Qiskit
- [ ] Complete my first quantum computing project

## 2027 roadmap

### January — Qubit simulator

- [ ] Learn vectors, matrices and complex numbers
- [ ] Practice linear algebra with NumPy
- [ ] Understand qubit state vectors
- [ ] Implement basic X, Z and Hadamard gates
- [ ] Calculate measurement probabilities
- [ ] Build and test a basic qubit simulator in Python
- [ ] Document results and limitations

### February — BB84

- [ ] Understand quantum measurement and basis selection
- [ ] Learn the BB84 protocol
- [ ] Simulate BB84 using Qiskit
- [ ] Explore simulated eavesdropping and measurement disturbance
- [ ] Document results and limitations

### March–April — Classical cryptography

- [ ] Learn modular arithmetic and prime numbers
- [ ] Study public-key cryptography and RSA
- [ ] Implement educational toy RSA in Python
- [ ] Write tests and explain why toy implementations are not production-secure

### May — Post-quantum fundamentals (preparation)

- [ ] Study why quantum computing affects RSA
- [ ] Learn basic lattice-based cryptography concepts
- [ ] Explore ML-KEM
- [ ] Prepare the benchmarking methodology

### June — RSA vs ML-KEM benchmark

- [ ] Select established cryptographic library implementations
- [ ] Record key/ciphertext sizes and operation latency
- [ ] Compare results using a consistent environment
- [ ] Document methodology, hardware, software versions and limitations
- [ ] Publish reproducible results

RSA and ML-KEM serve different cryptographic purposes, so this is an educational comparison rather than a claim that they are interchangeable. Toy RSA is not a meaningful production-security benchmark.

## Planned folder structure

```text
quantum-learning/
├── README.md
├── requirements.txt
├── notes/
│   ├── linear-algebra/
│   ├── quantum-fundamentals/
│   └── cryptography/
├── projects/
│   ├── 01-qubit-simulator/
│   ├── 02-bb84/
│   ├── 03-toy-rsa/
│   └── 04-rsa-mlkem-benchmark/
├── experiments/
│   └── qiskit/
└── tests/
```

Folders and code will be added as the work begins. Checklist items will only be marked complete when the corresponding work is done.

## Learning tools

Python · NumPy · Qiskit · Jupyter Notebook · Git

## Disclaimer

All experiments are for educational purposes. Toy cryptographic implementations must not be used to protect real data.

## Author

[Vijay Peddinti (VJ)](https://github.com/vijaaaayyyy) · [Portfolio](https://vjstory77.vercel.app)
