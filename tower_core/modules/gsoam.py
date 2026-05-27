"""GSOAM: Global Stability and Overturning Assessment Module - Module 03.

Dynamic overturning stability with gust response factor.
"""

import numpy as np


class GSOAM:
    """Global Stability and Overturning Assessment Module."""
    
    def __init__(self, f_stab_min: float = 1.50, theta_stab_max: float = 0.10):
        self.f_stab_min = f_stab_min
        self.theta_stab_max = theta_stab_max
        
    def overturning_stability(self, M_restoring: float, M_wind: float, 
                               M_operational: float = 0) -> float:
        """F_stability = M_restoring / (M_wind + M_operational)"""
        denominator = M_wind + M_operational
        if denominator <= 0:
            return float('inf')
        return M_restoring / denominator
    
    def gust_response_factor(self, z: float, z_ref: float = 10.0, 
                              I_ref: float = 0.16) -> float:
        """Davenport gust response factor G_wind"""
        # Simplified - returns typical value for dynamic structures
        return 1.8
    
    def pdelta_effect(self, P: float, delta: float, h: float) -> float:
        """Second-order P-delta moment M_pd = P·δ"""
        return P * delta
    
    def stability_index(self, P: float, delta: float, h: float, 
                        EI: float) -> float:
        """θ_stab = P·δ / (EI/h²)"""
        return P * delta / (EI / h**2)
    
    def guy_wire_tension(self, T0: float, delta_x: float, 
                         L: float, EA: float) -> float:
        """Guy wire tension under lateral displacement"""
        return T0 + EA * delta_x / L
    
    def wind_load(self, rho: float, Cd: float, A: float, V: float) -> float:
        """q = 0.5·ρ·C_d·A·V²"""
        return 0.5 * rho * Cd * A * V**2
