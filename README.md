# quantum-teleportation-simulation
Quantum Teleportation Simulator using Python and Qiskit
# Quantum Teleportation Simulator

A Python-based quantum computing project that simulates quantum teleportation using Qiskit and Qiskit Aer.

## Project Overview

Quantum teleportation is a quantum communication protocol that transfers an unknown quantum state from one qubit to another using quantum entanglement and classical communication.

This project implements the quantum teleportation protocol using three qubits:
- Qubit 0: Alice's original quantum state
- Qubit 1: Alice's entangled qubit
- Qubit 2: Bob's qubit

The simulation demonstrates Bell-pair creation, Bell-basis measurements, conditional quantum corrections and state-fidelity verification.

## Objectives

- Prepare an arbitrary single-qubit quantum state.
- Create an entangled Bell pair.
- Perform Alice's Bell-basis operations and measurements.
- Apply Bob's conditional X and Z corrections.
- Simulate the protocol using Qiskit Aer.
- Visualize Bob's measurement probabilities.
- Verify teleportation using quantum-state fidelity.

## Technologies Used

- Python
- Qiskit
- Qiskit Aer
- NumPy
- Matplotlib

## Quantum Circuit

The protocol follows these steps:

1. Prepare Alice's quantum state using rotation gates.
2. Create a Bell pair using Hadamard and CNOT gates.
3. Perform Bell-basis operations on Alice's qubits.
4. Measure Alice's two qubits.
5. Apply conditional corrections to Bob's qubit.
6. Measure Bob's final qubit.
7. Verify the quantum state using fidelity.

## Simulation Parameters

| Parameter | Value |
|---|---|
| Number of qubits | 3 |
| Number of classical bits | 3 |
| Simulation shots | 4,096 |
| Theta | π/3 |
| Phi | π/4 |
| Simulator | Qiskit AerSimulator |

## Results

### Bob's Measurement Probabilities

| Measurement | Probability |
|---|---:|
| 0 | 74.05% |
| 1 | 25.95% |

The measured probabilities are close to the theoretical probabilities of 75% and 25%.

### Quantum State Fidelity

**Fidelity: 0.9999999999999996**

This is approximately 1.0, indicating an almost perfect match between Alice's original quantum state and Bob's reconstructed state in the ideal verification circuit.

## Project Structure

```text
quantum-teleportation-simulator/
│
├── quantum_teleportation.py
├── teleportation_results.png
└── README.md
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/nehamalikA/quantum-teleportation-simulator.git
```

### 2. Navigate to the project

```bash
cd quantum-teleportation-simulator
```

### 3. Install dependencies

```bash
pip install numpy matplotlib qiskit qiskit-aer
```

### 4. Run the simulator

```bash
python3 quantum_teleportation.py
```

## Key Learnings

Through this project, I explored:

- Quantum superposition
- Quantum entanglement
- Bell states
- Quantum measurement
- Controlled quantum gates
- Quantum state fidelity
- Quantum circuit simulation using Qiskit

## Future Improvements

- Interactive quantum circuit visualization.
- Support for different input quantum states.
- Comparison of ideal and noisy quantum teleportation.
- Analysis of fidelity under different noise models.
- Interactive user interface.

## Author

**Neha Malik**

GitHub: [nehamalikA](https://github.com/nehamalikA)

---

*This project was developed as a hands-on exploration of quantum information processing and quantum communication using Python and Qiskit.*
