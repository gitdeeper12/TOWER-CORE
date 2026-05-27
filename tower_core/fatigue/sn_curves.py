"""Eurocode S-N curves for fatigue assessment."""

import numpy as np


class SNCurve:
    """S-N curve according to Eurocode 3."""
    
    # Eurocode FAT class database
    FAT_CLASSES = {
        "FAT50": {"C": 5.2e11, "m": 3.0, "Δσ_c": 50},
        "FAT63": {"C": 1.0e12, "m": 3.0, "Δσ_c": 63},
        "FAT71": {"C": 1.8e12, "m": 3.0, "Δσ_c": 71},
        "FAT80": {"C": 2.3e12, "m": 3.0, "Δσ_c": 80},
        "FAT90": {"C": 3.6e12, "m": 3.0, "Δσ_c": 90},
        "FAT100": {"C": 5.0e12, "m": 3.0, "Δσ_c": 100},
        "FAT112": {"C": 7.0e12, "m": 3.0, "Δσ_c": 112},
        "FAT125": {"C": 9.8e12, "m": 3.0, "Δσ_c": 125},
        "FAT140": {"C": 1.4e13, "m": 3.0, "Δσ_c": 140},
        "FAT160": {"C": 2.1e13, "m": 3.0, "Δσ_c": 160},
    }
    
    def __init__(self, fat_class: str = "FAT90"):
        self.fat_class = fat_class
        self.params = self.FAT_CLASSES.get(fat_class, self.FAT_CLASSES["FAT90"])
        
    def cycles_to_failure(self, delta_sigma_MPa: float) -> float:
        """N = C·Δσ^(-m)"""
        if delta_sigma_MPa <= 0:
            return float('inf')
        return self.params["C"] * delta_sigma_MPa**(-self.params["m"])
    
    def fatigue_limit(self) -> float:
        """Constant amplitude fatigue limit Δσ_L"""
        return self.params["Δσ_c"] * 0.5
    
    def cut_off_limit(self) -> float:
        """Cut-off limit for infinite life"""
        return self.params["Δσ_c"] * 0.2
    
    def damage_at_stress(self, delta_sigma_MPa: float, n_cycles: float) -> float:
        """Damage contribution from stress range."""
        N_f = self.cycles_to_failure(delta_sigma_MPa)
        return n_cycles / N_f if N_f > 0 else 0
