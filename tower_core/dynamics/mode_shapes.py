"""Mode shape extraction and analysis."""

import numpy as np


class ModeShapes:
    """Mode shape extraction utilities."""
    
    @staticmethod
    def normalize(phi: np.ndarray) -> np.ndarray:
        """Normalize mode shape to unit norm."""
        return phi / np.linalg.norm(phi)
    
    @staticmethod
    def orthogonality(phi_i: np.ndarray, phi_j: np.ndarray, M: np.ndarray) -> float:
        """Check orthogonality φ_iᵀ·M·φ_j."""
        return np.dot(phi_i, np.dot(M, phi_j))
    
    @staticmethod
    def mac(phi_i: np.ndarray, phi_j: np.ndarray) -> float:
        """Modal Assurance Criterion."""
        numerator = np.abs(np.dot(phi_i.conj(), phi_j))**2
        denominator = np.dot(phi_i.conj(), phi_i) * np.dot(phi_j.conj(), phi_j)
        return numerator / denominator if denominator > 0 else 0
    
    @staticmethod
    def mode_shape_curvature(phi: np.ndarray, z: np.ndarray) -> np.ndarray:
        """Compute mode shape curvature ∂²φ/∂z²."""
        return np.gradient(np.gradient(phi, z), z)
