"""Guyed mast tension and restoring force analysis."""

import numpy as np


class GuyWireAnalysis:
    """Guy wire tension and stability for guyed masts."""
    
    def __init__(self, E: float = 200e9, A: float = 1e-4):
        self.E = E
        self.A = A
        
    def tension(self, T0: float, delta: float, L: float) -> float:
        """T = T0 + EA·δ/L"""
        return T0 + self.E * self.A * delta / L
    
    def restoring_force(self, T: float, theta: float) -> float:
        """F_restoring = T·sin(θ)"""
        return T * np.sin(theta)
    
    def initial_tension(self, preload: float, area: float) -> float:
        """T0 = σ_preload·A"""
        return preload * area
    
    def guy_wire_stiffness(self, T0: float, L: float, theta: float) -> float:
        """K_guy = (EA/L)·sin²(θ) + (T0/L)·cos²(θ)"""
        K_axial = self.E * self.A / L
        K_geom = T0 / L
        return K_axial * np.sin(theta)**2 + K_geom * np.cos(theta)**2
    
    def natural_frequency_guyed(self, K_total: float, M: float) -> float:
        """f = (1/2π)·√(K_total/M)"""
        return (1 / (2 * np.pi)) * np.sqrt(K_total / M)
