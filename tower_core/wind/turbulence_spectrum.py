"""von Kármán turbulence spectrum."""

import numpy as np


class TurbulenceSpectrum:
    """von Kármán turbulence spectrum S_u(n,z)."""
    
    def __init__(self):
        pass
        
    def spectrum(self, n: float, z: float, u_star: float, L_u: float) -> float:
        """S_u(n) = 4·σ_u²·L_u/V / (1 + 70.8·(n·L_u/V)²)^(5/6)"""
        sigma_u = 2.5 * u_star  # Turbulence intensity
        V = self._mean_wind(z, u_star)
        
        f = n * L_u / V
        denominator = (1 + 70.8 * f**2)**(5/6)
        
        return 4 * sigma_u**2 * L_u / V / denominator
    
    def _mean_wind(self, z: float, u_star: float, z0: float = 0.05) -> float:
        """Mean wind from friction velocity V = u*/κ·ln(z/z0)"""
        kappa = 0.41
        return (u_star / kappa) * np.log(z / z0)
    
    def length_scale(self, z: float) -> float:
        """Turbulence length scale L_u = 100·(z/10)^0.25"""
        return 100 * (z / 10)**0.25
    
    def coherence(self, n: float, delta_z: float, V: float, C_z: float = 10) -> float:
        """Coherence function Coh(n,Δz) = exp(-C_z·n·Δz/V)"""
        return np.exp(-C_z * n * delta_z / V)
