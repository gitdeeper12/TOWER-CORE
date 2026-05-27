"""Stiffness degradation index S_deg computation."""

import numpy as np


class StiffnessDegradation:
    """S_deg = 1 - K_damaged/K_intact."""
    
    def __init__(self):
        self.K_intact = None
        self.K_damaged = None
        
    def index(self, K_intact: float, K_damaged: float) -> float:
        """S_deg = 1 - K_damaged/K_intact"""
        if K_intact <= 0:
            return 1.0
        return 1 - K_damaged / K_intact
    
    def effective_stiffness(self, K_intact: float, s_deg: float) -> float:
        """K_eff = K_intact·(1 - S_deg)"""
        return K_intact * (1 - s_deg)
    
    def natural_frequency_reduction(self, omega0: float, s_deg: float) -> float:
        """ω = ω₀·√(1 - S_deg)"""
        return omega0 * np.sqrt(max(0, 1 - s_deg))
    
    def combine_damage_mechanisms(self, s_fatigue: float, s_corrosion: float) -> float:
        """Combined degradation from multiple mechanisms."""
        return 1 - (1 - s_fatigue) * (1 - s_corrosion)
    
    def from_modal_test(self, f0: float, f_damaged: float) -> float:
        """S_deg = 1 - (f_damaged/f0)²"""
        return 1 - (f_damaged / f0)**2
