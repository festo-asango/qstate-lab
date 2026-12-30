import numpy as np

class QuantumState:
    """A modular quantum state simulator."""
    def __init__(self, n_qubits):
        self.n_qubits = n_qubits
        self.state = np.zeros(2**n_qubits, dtype=complex)
        self.state[0] = 1.0  # Initialized to |00...0>

    def apply_gate(self, gate_matrix, target_qubit):
        """
        Applies a single-qubit gate to a target qubit.
        gate_matrix: 2x2 complex matrix
        target_qubit: integer, 0-indexed from right to left
        """
        if gate_matrix.shape != (2, 2):
            raise ValueError("Gate must be a 2x2 matrix")

        # Identity operator for the full Hilbert space
        full_gate = np.array([[1.0]])
        for i in range(self.n_qubits - 1, -1, -1):
            if i == target_qubit:
                full_gate = np.kron(full_gate, gate_matrix)
            else:
                full_gate = np.kron(full_gate, np.eye(2))

        self.state = np.dot(full_gate, self.state)

    def measure(self, target_qubit):
        """Measures a qubit in the computational basis."""
        # Simple projection measurement
        # Probability of state 0 for qubit i is sum of |state|^2 where bit i is 0
        prob_0 = 0.0
        for i in range(2**self.n_qubits):
            if not (i & (1 << (self.n_qubits - 1 - target_qubit))):
                prob_0 += np.abs(self.state[i])**2

        outcome = 0 if np.random.rand() < prob_0 else 1

        # Collapse the state
        # ... implementation would go here ...
        return outcome

if __name__ == "__main__":
    # Simple test
    qs = QuantumState(1)
    H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    qs.apply_gate(H, 0)
    print("State after Hadamard:", qs.state)
