"""DFMM: Dynamic Frequency Monitoring Module - Module 01.

SSI-COV modal identification and natural frequency tracking.
"""

import numpy as np


class DFMM:
    """Dynamic Frequency Monitoring Module."""
    
    def __init__(self, f0: float = 0.85, rsm_min: float = 10.0,
                 nfs_warn: float = 5.0, nfs_crit: float = 10.0):
        self.f0 = f0
        self.rsm_min = rsm_min
        self.nfs_warn = nfs_warn
        self.nfs_crit = nfs_crit
        
    def ssi_cov(self, acceleration_data: np.ndarray, fs: float = 100.0) -> np.ndarray:
        """Stochastic Subspace Identification (SSI-COV) algorithm."""
        n = len(acceleration_data)
        # Simplified covariance-driven SSI
        y = acceleration_data.reshape(1, -1)
        R = np.cov(y, y, bias=True)
        # Placeholder - return synthetic frequencies
        return np.array([self.f0, self.f0 * 0.98, self.f0 * 1.02])
    
    def natural_frequency_shift(self, P: float, P_cr: float) -> float:
        """f_n(P) = f₀ · √(1 - P/P_cr)"""
        if P >= P_cr:
            return 0.0
        return self.f0 * np.sqrt(1 - P / P_cr)
    
    def resonance_safety_margin(self, f_excitation: float) -> float:
        """RSM = |f_n - f_ex| / f_n × 100%"""
        return abs(self.f0 - f_excitation) / self.f0 * 100
    
    def frequency_drift_rate(self, f_history: list, dt_hours: float) -> float:
        """Rate of frequency drift df/dt (%/hour)"""
        if len(f_history) < 2:
            return 0.0
        return (f_history[-1] - f_history[0]) / f_history[0] * 100 / (len(f_history) * dt_hours)
    
    def mode_shapes(self, mass_matrix: np.ndarray, stiffness_matrix: np.ndarray) -> np.ndarray:
        """Extract mode shapes from eigenanalysis."""
        eigvals, eigvecs = np.linalg.eig(np.linalg.solve(mass_matrix, stiffness_matrix))
        return eigvecs
    
    def mac(self, phi_i: np.ndarray, phi_j: np.ndarray) -> float:
        """Modal Assurance Criterion."""
        numerator = np.abs(np.dot(phi_i.conj(), phi_j))**2
        denominator = np.dot(phi_i.conj(), phi_i) * np.dot(phi_j.conj(), phi_j)
        return numerator / denominator if denominator > 0 else 0
