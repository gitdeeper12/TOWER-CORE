"""Remaining life prediction based on degradation rate."""

import numpy as np


class RemainingLife:
    """Remaining service life estimation."""
    
    def __init__(self, d_critical: float = 1.0):
        self.d_critical = d_critical
        
    def linear_extrapolation(self, d_current: float, d_rate_per_year: float) -> float:
        """T_rem = (d_critical - d_current) / d_rate"""
        if d_rate_per_year <= 0:
            return float('inf')
        return (self.d_critical - d_current) / d_rate_per_year
    
    def exponential_extrapolation(self, d_current: float, 
                                   lambda_rate: float) -> float:
        """T_rem = ln(d_critical/d_current)/λ"""
        if lambda_rate <= 0:
            return float('inf')
        return np.log(self.d_critical / d_current) / lambda_rate
    
    def fatigue_remaining(self, d_fatigue: float, annual_damage_rate: float) -> float:
        """Remaining fatigue life based on Palmgren-Miner."""
        if annual_damage_rate <= 0:
            return float('inf')
        return (1 - d_fatigue) / annual_damage_rate
    
    def corrosion_remaining(self, t_current: float, 
                            corrosion_rate: float) -> float:
        """Remaining life from corrosion model."""
        if corrosion_rate <= 0:
            return float('inf')
        return (self.d_critical - t_current) / corrosion_rate
    
    def confidence_interval(self, remaining_life: float, 
                            uncertainty: float = 0.2) -> tuple:
        """80% confidence interval for remaining life."""
        return (remaining_life * (1 - uncertainty), 
                remaining_life * (1 + uncertainty))
