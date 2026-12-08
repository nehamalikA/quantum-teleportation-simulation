import numpy as np
import matplotlib.pyplot as plt

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.quantum_info import (
    Statevector,
    partial_trace,
    state_fidelity
)

print("Quantum Teleportation Simulator")
print("--------------------------------")
# Step 1: Create a quantum circuit
qc = QuantumCircuit(3, 3)

# Step 2: Define Alice's unknown quantum state
theta = np.pi / 3
phi = np.pi / 4

# Prepare the state on qubit 0
qc.ry(theta, 0)
qc.rz(phi, 0)

# Display the circuit
print("\nAlice's quantum state:")
print(qc.draw())
# Step 3: Create an entangled Bell pair

# Apply Hadamard gate to Alice's second qubit
qc.h(1)

# Entangle Alice's qubit with Bob's qubit
qc.cx(1, 2)

# Display updated circuit
print("\nCircuit after Bell pair creation:")
print(qc.draw())
# Step 4: Alice performs measurements

# Alice applies CNOT between her original qubit and entangled qubit
qc.cx(0, 1)

# Apply Hadamard to the original qubit
qc.h(0)

# Measure Alice's two qubits
qc.measure(0, 0)
qc.measure(1, 1)

print("\nCircuit after Alice's measurements:")
print(qc.draw())
# Step 5: Bob applies conditional correction gates

# Apply X correction if Alice's second measurement is 1
with qc.if_test((qc.clbits[1], 1)):
    qc.x(2)

# Apply Z correction if Alice's first measurement is 1
with qc.if_test((qc.clbits[0], 1)):
    qc.z(2)

print("\nFinal teleportation circuit:")
print(qc.draw())
from qiskit import transpile
# Step 6: Measure Bob's final qubit
qc.measure(2, 2)

# Step 7: Run quantum simulation
simulator = AerSimulator()

compiled_circuit = transpile(qc, simulator)

job = simulator.run(compiled_circuit, shots=4096)

result = job.result()

counts = result.get_counts()

print("\nTeleportation Measurement Results:")
print(counts)

# Extract Bob's measurement results
bob_results = {"0": 0, "1": 0}

for bitstring, count in counts.items():
    bob_bit = bitstring.replace(" ", "")[0]
    bob_results[bob_bit] += count

print("\nBob's final measurement:")
print(bob_results)

print("\nBob's measurement probabilities:")
prob_0 = bob_results["0"] / 4096
prob_1 = bob_results["1"] / 4096
print("Probability of 0:", bob_results["0"] / 4096)
print("Probability of 1:", bob_results["1"] / 4096)
# Step 8: Visualize Bob's measurement results

states = ["0", "1"]

probabilities = [prob_0, prob_1]

plt.figure(figsize=(8, 5))

plt.bar(states, probabilities)

plt.title("Quantum Teleportation - Bob's Measurement Results")
plt.xlabel("Qubit State")
plt.ylabel("Probability")

plt.ylim(0, 1)
plt.grid(axis="y", alpha=0.3)

plt.savefig("teleportation_results.png", dpi=300)

plt.show()


# Step 9: Verify quantum teleportation using state fidelity

# Prepare Alice's original state
original_circuit = QuantumCircuit(1)
original_circuit.ry(theta, 0)
original_circuit.rz(phi, 0)

original_state = Statevector.from_instruction(original_circuit)

# Create a separate verification circuit
verification = QuantumCircuit(3)

# Prepare Alice's original state
verification.ry(theta, 0)
verification.rz(phi, 0)

# Create an entangled Bell pair
verification.h(1)
verification.cx(1, 2)

# Alice's Bell-basis operations
verification.cx(0, 1)
verification.h(0)

# Coherent versions of Bob's corrections
# X correction controlled by Alice's second qubit
verification.cx(1, 2)

# Z correction controlled by Alice's first qubit
verification.cz(0, 2)

# Obtain the final three-qubit state
final_state = Statevector.from_instruction(verification)

# Trace out Alice's two qubits
bob_state = partial_trace(final_state, [0, 1])

# Calculate teleportation fidelity
fidelity = state_fidelity(original_state, bob_state)

print("\nQuantum Teleportation Verification")
print("----------------------------------")
print("Original state:", original_state)
print("Bob's state:", bob_state)
print("Teleportation fidelity:", fidelity)
