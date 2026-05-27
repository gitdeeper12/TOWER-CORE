"""IIW hot-spot stress method for welded joints."""

import numpy as np


class HotSpotStress:
    """IIW hot-spot stress extrapolation."""
    
    @staticmethod
    def linear_extrapolation(stress_4mm: float, stress_8mm: float) -> float:
        """Linear extrapolation to weld toe (IIW recommended)."""
        # σ_hs = 1.5·σ_4mm - 0.5·σ_8mm
        return 1.5 * stress_4mm - 0.5 * stress_8mm
    
    @staticmethod
    def quadratic_extrapolation(stress_4mm: float, stress_8mm: float, 
                                 stress_12mm: float) -> float:
        """Quadratic extrapolation (alternative method)."""
        # σ_hs = 2.25·σ_4mm - 1.5·σ_8mm + 0.25·σ_12mm
        return 2.25 * stress_4mm - 1.5 * stress_8mm + 0.25 * stress_12mm
    
    @staticmethod
    def structural_stress_concentration(K_t: float, sigma_nominal: float) -> float:
        """σ_hs = K_t·σ_nominal"""
        return K_t * sigma_nominal
    
    @staticmethod
    def weld_geometry_factor(theta: float, rho: float, t: float) -> float:
        """Weld geometry correction factor."""
        return 1 + 0.2 * (1 - 2 * theta / np.pi) * np.sqrt(t / rho)
