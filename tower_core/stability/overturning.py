"""Overturning stability factor computation."""

import numpy as np


class OverturningStability:
    """Overturning stability for vertical towers."""
    
    def __init__(self, f_stab_min: float = 1.50):
        self.f_stab_min = f_stab_min
        
    def factor(self, M_restoring: float, M_overturning: float) -> float:
        """F_stability = M_restoring / M_overturning"""
        if M_overturning <= 0:
            return float('inf')
        return M_restoring / M_overturning
    
    def restoring_moment(self, W: float, B: float) -> float:
        """M_restoring = W·B/2"""
        return W * B / 2
    
    def overturning_moment(self, F_h: float, H: float) -> float:
        """M_overturning = F_h·H"""
        return F_h * H
    
    def is_stable(self, f_stab: float) -> bool:
        """Check if stability factor meets requirement."""
        return f_stab >= self.f_stab_min
    
    def stability_margin(self, f_stab: float) -> float:
        """Stability margin percentage."""
        return (f_stab - self.f_stab_min) / self.f_stab_min * 100
