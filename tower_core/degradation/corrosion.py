"""ISO 9224 corrosion rate model for atmospheric corrosion."""

import numpy as np


class CorrosionModel:
    """ISO 9224 corrosion rate prediction."""
    
    # Corrosion categories (ISO 9223)
    CORROSIVITY = {
        "C1": {"r_initial": 0.0, "r_steady": 0.0},      # Very low
        "C2": {"r_initial": 1.0, "r_steady": 0.1},      # Low
        "C3": {"r_initial": 3.0, "r_steady": 0.3},      # Medium
        "C4": {"r_initial": 7.0, "r_steady": 0.7},      # High
        "C5": {"r_initial": 12.0, "r_steady": 1.2},     # Very high
    }
    
    def __init__(self, category: str = "C3", rho_steel: float = 7850):
        self.category = category
        self.params = self.CORROSIVITY.get(category, self.CORROSIVITY["C3"])
        self.rho_steel = rho_steel
        
    def thickness_loss(self, t_years: float) -> float:
        """Δd = r_initial·t + r_steady·(t - 1) for t > 1"""
        if t_years <= 1:
            return self.params["r_initial"] * t_years
        else:
            return self.params["r_initial"] + self.params["r_steady"] * (t_years - 1)
    
    def mass_loss(self, area: float, t_years: float) -> float:
        """Δm = ρ·A·Δd"""
        delta_d = self.thickness_loss(t_years) / 1000  # mm to m
        return self.rho_steel * area * delta_d
    
    def stiffness_reduction(self, D_original: float, delta_d: float) -> float:
        """I/I₀ = (D - Δd)⁴/D⁴ for circular section"""
        D_remaining = D_original - delta_d / 1000
        if D_remaining <= 0:
            return 1.0
        return (D_remaining / D_original)**4
    
    def remaining_life(self, D_original: float, D_min: float) -> float:
        """Years to reach minimum thickness."""
        delta_d_crit = (D_original - D_min) * 1000  # mm
        # Solve simplified corrosion model
        if delta_d_crit <= self.params["r_initial"]:
            return delta_d_crit / self.params["r_initial"]
        else:
            return 1 + (delta_d_crit - self.params["r_initial"]) / self.params["r_steady"]
