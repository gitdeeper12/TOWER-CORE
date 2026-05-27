"""Modal Assurance Criterion (MAC) for mode shape comparison."""

import numpy as np


class ModalAssuranceCriterion:
    """MAC for comparing mode shapes."""
    
    @staticmethod
    def compute(phi_i: np.ndarray, phi_j: np.ndarray) -> float:
        """MAC(φ_i, φ_j) = |φ_i*·φ_j|² / (|φ_i·φ_i|·|φ_j·φ_j|)"""
        numerator = np.abs(np.dot(phi_i.conj(), phi_j))**2
        denominator = np.dot(phi_i.conj(), phi_i) * np.dot(phi_j.conj(), phi_j)
        return numerator / denominator if denominator > 0 else 0
    
    @staticmethod
    def mac_matrix(modes: np.ndarray) -> np.ndarray:
        """Compute MAC matrix for multiple modes."""
        n_modes = modes.shape[1]
        mac_matrix = np.zeros((n_modes, n_modes))
        for i in range(n_modes):
            for j in range(n_modes):
                mac_matrix[i, j] = ModalAssuranceCriterion.compute(modes[:, i], modes[:, j])
        return mac_matrix
    
    @staticmethod
    def is_correlated(mac_value: float, threshold: float = 0.8) -> bool:
        """Check if modes are correlated."""
        return mac_value > threshold
    
    @staticmethod
    def validate_modes(mac_matrix: np.ndarray, threshold: float = 0.8) -> bool:
        """Validate that diagonal elements are high and off-diagonal are low."""
        n = mac_matrix.shape[0]
        for i in range(n):
            if mac_matrix[i, i] < 0.9:  # Self-correlation should be high
                return False
            for j in range(n):
                if i != j and mac_matrix[i, j] > threshold:
                    return False
        return True
