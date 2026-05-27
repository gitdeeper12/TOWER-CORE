"""First-order eigenvalue perturbation analysis."""

import numpy as np


class FrequencyPerturbation:
    """Eigenvalue sensitivity analysis."""
    
    @staticmethod
    def first_order_perturbation(phi: np.ndarray, delta_K: np.ndarray, 
                                  omega: float) -> float:
        """δω² = φᵀ·ΔK·φ"""
        delta_omega2 = np.dot(phi, np.dot(delta_K, phi))
        return delta_omega2 / (2 * omega)
    
    @staticmethod
    def stiffness_sensitivity(E: float, I: float, dE: float, dI: float) -> float:
        """Sensitivity of stiffness to material and geometric changes."""
        K = E * I
        dK = dE * I + E * dI
        return dK / K
    
    @staticmethod
    def frequency_sensitivity_to_stiffness(dK_K: float) -> float:
        """dω/ω = 0.5·dK/K"""
        return 0.5 * dK_K
    
    @staticmethod
    def frequency_shift_from_damage(omega0: float, d: float) -> float:
        """ω = ω₀·√(1-d)"""
        return omega0 * np.sqrt(max(0, 1 - d))
