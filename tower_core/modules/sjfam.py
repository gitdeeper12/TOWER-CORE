"""SJFAM: Structural Joint Fatigue Assessment Module - Module 02.

Rainflow cycle counting and Palmgren-Miner damage accumulation.
"""

import numpy as np


class SJFAM:
    """Structural Joint Fatigue Assessment Module."""
    
    # S-N curve parameters for FAT classes (Eurocode 3)
    FAT_CLASSES = {
        "FAT90": {"C": 3.6e12, "m": 3.0, "Δσ_c": 90},
        "FAT100": {"C": 5.0e12, "m": 3.0, "Δσ_c": 100},
        "FAT125": {"C": 9.8e12, "m": 3.0, "Δσ_c": 125},
    }
    
    def __init__(self, fatigue_class: str = "FAT90", d_limit: float = 0.80, d_crit: float = 1.00):
        self.fatigue_class = fatigue_class
        self.d_limit = d_limit
        self.d_crit = d_crit
        self.params = self.FAT_CLASSES.get(fatigue_class, self.FAT_CLASSES["FAT90"])
    
    def cycles_to_failure(self, delta_sigma_MPa: float) -> float:
        """N = C·Δσ^(-m)"""
        return self.params["C"] * delta_sigma_MPa**(-self.params["m"])
    
    def rainflow_counting(self, stress_history: np.ndarray) -> tuple:
        """ASTM E1049-85 rainflow cycle counting."""
        # Simplified rainflow algorithm
        peaks = []
        for i in range(1, len(stress_history) - 1):
            if (stress_history[i] > stress_history[i-1] and 
                stress_history[i] > stress_history[i+1]):
                peaks.append(stress_history[i])
            elif (stress_history[i] < stress_history[i-1] and 
                  stress_history[i] < stress_history[i+1]):
                peaks.append(stress_history[i])
        
        if len(peaks) < 2:
            return [], []
        
        cycles = []
        amplitudes = []
        for i in range(len(peaks) - 1):
            amplitude = abs(peaks[i+1] - peaks[i]) / 2
            amplitudes.append(amplitude)
            cycles.append(1)
        
        return cycles, amplitudes
    
    def palmgren_miner(self, cycles: list, amplitudes: list) -> float:
        """D = Σ n_i / N_i"""
        damage = 0.0
        for n_i, sigma_a in zip(cycles, amplitudes):
            N_i = self.cycles_to_failure(sigma_a * 2)  # Stress range = 2× amplitude
            damage += n_i / N_i if N_i > 0 else 0
        return min(damage, 1.0)
    
    def goodman_correction(self, sigma_a: float, sigma_m: float, sigma_UTS: float = 500) -> float:
        """σ_a,eq = σ_a / (1 - σ_m/σ_UTS)"""
        if sigma_m >= sigma_UTS:
            return float('inf')
        return sigma_a / (1 - sigma_m / sigma_UTS)
    
    def hot_spot_stress(self, strain_gauges: list, distances: list) -> float:
        """IIW hot-spot stress extrapolation to weld toe."""
        # Linear extrapolation from 4mm and 8mm (simplified)
        if len(strain_gauges) >= 2:
            return 2 * strain_gauges[0] - strain_gauges[1]
        return strain_gauges[0]
