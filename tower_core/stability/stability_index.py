"""Stability index for P-delta assessment."""

import numpy as np


class StabilityIndex:
    """Stability index θ_stab = P·δ / (EI/h²)."""
    
    def __init__(self, theta_max: float = 0.10):
        self.theta_max = theta_max
        
    def compute(self, P: float, delta: float, h: float, EI: float) -> float:
        """θ_stab = P·δ / (EI/h²)"""
        return P * delta / (EI / h**2)
    
    def is_satisfactory(self, theta: float) -> bool:
        """Check if stability index is within limits."""
        return theta <= self.theta_max
    
    def requires_second_order(self, theta: float) -> bool:
        """Check if second-order analysis is required."""
        return theta > 0.05
    
    def amplification_factor(self, theta: float) -> float:
        """δ_2nd = δ_1st / (1 - θ)"""
        return 1 / (1 - theta) if theta < 1 else float('inf')
    
    def critical_load_factor(self, theta: float) -> float:
        """λ_cr = 1/θ"""
        return 1 / theta if theta > 0 else float('inf')
