"""Natural frequency computation under axial load."""

import numpy as np


class NaturalFrequency:
    """Natural frequency analysis for vertical towers."""
    
    def __init__(self, f0: float = 0.85, E: float = 200e9, I: float = 1e-3, 
                 rho: float = 7850, A: float = 0.01):
        self.f0 = f0  # Initial natural frequency (Hz)
        self.E = E    # Young's modulus (Pa)
        self.I = I    # Moment of inertia (m^4)
        self.rho = rho  # Density (kg/m³)
        self.A = A      # Cross-sectional area (m²)
        
    def frequency_shift(self, P: float, P_cr: float) -> float:
        """f_n(P) = f₀ · √(1 - P/P_cr)"""
        if P >= P_cr:
            return 0.0
        return self.f0 * np.sqrt(1 - P / P_cr)
    
    def critical_load(self, h: float) -> float:
        """Euler buckling load P_cr = π²·E·I / (2h)²"""
        return np.pi**2 * self.E * self.I / (2 * h)**2
    
    def mass_per_unit_length(self) -> float:
        """μ = ρ·A"""
        return self.rho * self.A
    
    def natural_frequency_from_stiffness(self, K: float, M: float) -> float:
        """f = (1/2π)·√(K/M)"""
        return (1 / (2 * np.pi)) * np.sqrt(K / M)
