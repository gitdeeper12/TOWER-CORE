"""Vortex-induced vibration (VIV) analysis."""

import numpy as np


class VortexInducedVibration:
    """Vortex shedding and lock-in analysis."""
    
    def __init__(self, St: float = 0.2):
        self.St = St  # Strouhal number
        
    def shedding_frequency(self, V: float, D: float) -> float:
        """f_s = St·V/D"""
        return self.St * V / D
    
    def lock_in_range(self, f_n: float, D: float) -> tuple:
        """Lock-in wind speed range V = f_n·D/St ± 20%"""
        V_center = f_n * D / self.St
        return (0.8 * V_center, 1.2 * V_center)
    
    def is_lock_in(self, V: float, f_n: float, D: float, tolerance: float = 0.1) -> bool:
        """Check if current wind speed causes lock-in."""
        f_s = self.shedding_frequency(V, D)
        return abs(f_s - f_n) / f_n < tolerance
    
    def amplitude_ratio(self, Sc: float) -> float:
        """Y_max/D = 1.2 / (1 + Sc) (simplified)"""
        return 1.2 / (1 + Sc)
    
    def scrution_number(self, m_e: float, zeta: float, rho: float, D: float) -> float:
        """Sc = 4π·m_e·ζ / (ρ·D²)"""
        return 4 * np.pi * m_e * zeta / (rho * D**2)
    
    def critical_speed(self, f_n: float, D: float) -> float:
        """V_crit = f_n·D/St"""
        return f_n * D / self.St
