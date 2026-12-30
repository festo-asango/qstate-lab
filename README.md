# qstate-lab
A modular quantum state simulator (state-vector and density-matrix) in Python.

## Features
- State-vector simulation.
- Single-qubit quantum gate application.
- Basic measurement functionality.

## Usage
```python
from simulator import QuantumState
import numpy as np

# Create a 1-qubit state
qs = QuantumState(1)
# Apply Hadamard gate
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
qs.apply_gate(H, 0)
print(qs.state)
```

## License
MIT
