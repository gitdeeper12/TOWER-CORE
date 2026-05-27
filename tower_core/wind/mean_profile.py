"""Mean wind profile using power law."""

import numpy as np


class MeanWindProfile:
    """Power law mean wind profile V_mean(z) = V_ref·(z/z_ref)^α."""
    
    # Terrain categories (ASCE 7)
    TERRAIN = {
        "A": {"alpha": 0.10, "z0": 0.01},   # Open water
        "B": {"alpha": 0.15, "z0": 0.05},   # Open terrain
        "C": {"alpha": 0.20, "z0": 0.30},   # Suburban
        "D": {"alpha": 0.25, "z0": 1.00},   # Urban
    }
    
    def __init__(self, terrain: str = "B", z_ref: float = 10.0):
        self.terrain = terrain
        self.z_ref = z_ref
        self.params = self.TERRAIN.get(terrain, self.TERRAIN["B"])
        
    def velocity(self, z: float, V_ref: float) -> float:
        """V_mean(z) = V_ref·(z/z_ref)^α"""
        if z <= 0:
            return 0
        return V_ref * (z / self.z_ref)**self.params["alpha"]
    
    def velocity_profile(self, heights: np.ndarray, V_ref: float) -> np.ndarray:
        """Compute velocity at multiple heights."""
        return np.array([self.velocity(z, V_ref) for z in heights])
    
    def shear_stress(self, z: float, rho: float, V_ref: float) -> float:
        """τ(z) = ρ·u*² where u* = V(z)·κ/ln(z/z0)"""
        kappa = 0.41
        V_z = self.velocity(z, V_ref)
        u_star = V_z * kappa / np.log(z / self.params["z0"])
        return rho * u_star**2
    
    def roughness_length(self) -> float:
        """Return roughness length z0"""
        return self.params["z0"]
