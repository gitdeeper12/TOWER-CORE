"""Chaboche continuum damage mechanics model."""

import numpy as np


class ChabocheDamage:
    """Chaboche non-linear damage accumulation model."""
    
    def __init__(self, beta: float = 1.0, alpha: float = 1.0):
        self.beta = beta
        self.alpha = alpha
        
    def damage_rate(self, sigma: float, D: float, sigma_u: float) -> float:
        """dD/dN = [σ/(σ_u·(1-D))]^β"""
        if D >= 1.0:
            return 0.0
        return (sigma / (sigma_u * (1 - D)))**self.beta
    
    def integrate_damage(self, sigma: float, sigma_u: float, 
                         n_cycles: float) -> float:
        """D = 1 - [1 - (σ/σ_u)^β·n]^(1/(β+1))"""
        term = (sigma / sigma_u)**self.beta * n_cycles
        if term >= 1.0:
            return 1.0
        return 1 - (1 - term)**(1 / (self.beta + 1))
    
    def cycles_to_failure(self, sigma: float, sigma_u: float) -> float:
        """N_f = (β+1)⁻¹·(σ_u/σ)^β"""
        return (1 / (self.beta + 1)) * (sigma_u / sigma)**self.beta
    
    def effective_stress(self, sigma: float, D: float) -> float:
        """σ_eff = σ/(1-D)"""
        return sigma / (1 - D) if D < 1 else float('inf')
    
    def damage_coupling(self, E0: float, D: float) -> float:
        """E = E₀·(1-D)"""
        return E0 * (1 - D)
