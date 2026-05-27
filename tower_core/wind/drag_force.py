"""Wind drag force calculation."""

import numpy as np


class DragForce:
    """Drag force q(z) = 0.5·ρ·C_d·A(z)·V(z)²."""
    
    def __init__(self, rho: float = 1.225, Cd: float = 1.2):
        self.rho = rho
        self.Cd = Cd
        
    def force(self, A: float, V: float) -> float:
        """F = 0.5·ρ·C_d·A·V²"""
        return 0.5 * self.rho * self.Cd * A * V**2
    
    def pressure(self, V: float) -> float:
        """q = 0.5·ρ·V²"""
        return 0.5 * self.rho * V**2
    
    def distributed_force(self, heights: np.ndarray, diameters: np.ndarray, 
                          V_profile: np.ndarray) -> np.ndarray:
        """Distributed force along tower height."""
        forces = []
        for i in range(len(heights)):
            A = diameters[i] * 1.0  # Unit length area
            forces.append(self.force(A, V_profile[i]))
        return np.array(forces)
    
    def total_force(self, heights: np.ndarray, diameters: np.ndarray,
                    V_profile: np.ndarray) -> float:
        """Integrate distributed force over height."""
        forces = self.distributed_force(heights, diameters, V_profile)
        return np.trapz(forces, heights)
    
    def overturning_moment(self, heights: np.ndarray, diameters: np.ndarray,
                           V_profile: np.ndarray) -> float:
        """Integrate moment from distributed forces."""
        forces = self.distributed_force(heights, diameters, V_profile)
        return np.trapz(forces * heights, heights)
