"""P-delta geometric nonlinearity analysis."""

import numpy as np


class PDeltaEffect:
    """Second-order P-delta effects in towers."""
    
    def __init__(self, E: float = 200e9, I: float = 1e-3):
        self.E = E
        self.I = I
        
    def additional_moment(self, P: float, delta: float) -> float:
        """M_pd = P·δ"""
        return P * delta
    
    def geometric_stiffness(self, P: float, h: float) -> float:
        """K_G = P/h (negative geometric stiffness)"""
        return P / h
    
    def total_stiffness(self, K_elastic: float, P: float, h: float) -> float:
        """K_total = K_elastic - P/h"""
        return K_elastic - P / h
    
    def critical_load(self, K_elastic: float, h: float) -> float:
        """P_cr = K_elastic·h"""
        return K_elastic * h
    
    def effective_length_factor(self, P: float, P_cr: float) -> float:
        """k = √(P_cr/P)"""
        if P <= 0:
            return 1.0
        return np.sqrt(P_cr / P)
