import numpy as np

class QuantumState:
    def __init__(self, n_qubits):
        self.n_qubits = n_qubits
        self.state = np.zeros(2**n_qubits, dtype=complex)
        self.state[0] = 1.0

    def apply_gate(self, gate, target):
        pass # To be implemented
