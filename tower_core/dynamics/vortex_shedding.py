"""Vortex shedding lock-in assessment for vertical towers."""

import numpy as np


class VortexShedding:
    """Vortex-induced vibration analysis."""
    
    def __init__(self, St: float = 0.2):
        self.St = St  # Strouhal number
        
    def shedding_frequency(self, V: float, D: float) -> float:
        """f_s = St·V/D"""
        return self.St * V / D
    
    def lock_in_range(self, f_n: float, D: float) -> tuple:
        """Lock-in wind speed range V = f_n·D/St"""
        V_lock = f_n * D / self.St
        return (0.8 * V_lock, 1.2 * V_lock)
    
    def is_lock_in(self, f_s: float, f_n: float, tolerance: float = 0.1) -> bool:
        """Check if shedding frequency is close to natural frequency."""
        return abs(f_s - f_n) / f_n < tolerance
    
    def scrution_number(self, m_e: float, zeta: float, rho: float, D: float) -> float:
        """Scruton number Sc = 4π·m_e·ζ / (ρ·D²)"""
        return 4 * np.pi * m_e * zeta / (rho * D**2)
    
    def max_amplitude(self, Sc: float, D: float) -> float:
        """Maximum lock-in amplitude Y_max/D (simplified)"""
        if Sc < 10:
            return 1.0
        elif Sc < 20:
            return 0.5
        else:
            return 0.1
