"""Davenport gust response factor for dynamic wind loading."""

import numpy as np


class GustResponse:
    """Davenport gust response factor G_wind."""
    
    def __init__(self, z_ref: float = 10.0, I_ref: float = 0.16):
        self.z_ref = z_ref
        self.I_ref = I_ref
        
    def gust_factor(self, z: float, f_n: float, z0: float = 0.05) -> float:
        """Davenport gust response factor G_wind(z,f_n)"""
        # Simplified - returns typical value
        # Full implementation would include turbulence intensity,
        # resonance response factor, and background response
        
        if f_n > 1.0:
            return 1.8  # Dynamic structures
        else:
            return 2.0  # Flexible structures
    
    def turbulence_intensity(self, z: float, z0: float = 0.05) -> float:
        """I_u(z) = I_ref·(z/z_ref)^(-α)"""
        alpha = 0.15  # Terrain exponent
        return self.I_ref * (z / self.z_ref)**(-alpha)
    
    def peak_velocity_pressure(self, rho: float, V_mean: float, G: float) -> float:
        """q_peak = 0.5·ρ·(G·V_mean)²"""
        V_peak = G * V_mean
        return 0.5 * rho * V_peak**2
    
    def resonant_response_factor(self, Sc: float, f_n: float, zeta: float) -> float:
        """Resonant response factor R"""
        # Simplified
        return 0.5 / (zeta * Sc) if zeta > 0 else 0
