"""Palmgren-Miner linear cumulative damage rule."""

import numpy as np


class PalmgrenMiner:
    """Linear cumulative fatigue damage D = Σ n_i/N_i."""
    
    def __init__(self, damage_limit: float = 0.80):
        self.damage_limit = damage_limit
        self.D = 0.0
        
    def accumulate(self, cycles: list, N_f: list) -> float:
        """Accumulate damage from multiple cycles."""
        damage = 0.0
        for n_i, N_i in zip(cycles, N_f):
            if N_i > 0:
                damage += n_i / N_i
        self.D = damage
        return self.D
    
    def from_amplitudes(self, amplitudes: list, cycles: list, sn_curve) -> float:
        """Accumulate damage using S-N curve."""
        damage = 0.0
        for n_i, sigma_a in zip(cycles, amplitudes):
            N_i = sn_curve.cycles_to_failure(2 * sigma_a)  # Stress range = 2× amplitude
            damage += n_i / N_i if N_i > 0 else 0
        self.D = damage
        return self.D
    
    def reset(self):
        """Reset cumulative damage."""
        self.D = 0.0
    
    def is_failed(self) -> bool:
        """Check if fatigue failure has occurred (D ≥ 1.0)."""
        return self.D >= 1.0
    
    def is_warning(self) -> bool:
        """Check if damage exceeds warning threshold."""
        return self.D >= self.damage_limit
    
    def remaining_life(self, damage_rate_per_year: float) -> float:
        """Estimate remaining service life in years."""
        if damage_rate_per_year <= 0:
            return float('inf')
        return (1.0 - self.D) / damage_rate_per_year
