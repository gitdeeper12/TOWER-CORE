"""Safety metrics computation: TSII, NFS, RSM, S_deg."""

import numpy as np


class SafetyMetrics:
    """Compute tower safety performance metrics."""
    
    @staticmethod
    def tsii(s_deg: float, f_stability: float, fatigue_damage: float,
             f_stab_min: float = 1.50, damage_limit: float = 0.80) -> float:
        """TSII = 0.40·(1-S_deg) + 0.35·(F_stab/f_stab_min) + 0.25·(1-D_fat/damage_limit)"""
        term1 = 0.40 * (1 - min(s_deg, 1.0))
        term2 = 0.35 * (f_stability / f_stab_min)
        term3 = 0.25 * (1 - min(fatigue_damage / damage_limit, 1.0))
        return term1 + term2 + term3
    
    @staticmethod
    def nfs(f_current: float, f_initial: float) -> float:
        """Natural Frequency Shift percentage."""
        return abs(f_current - f_initial) / f_initial * 100
    
    @staticmethod
    def rsm(f_n: float, f_excitation: float) -> float:
        """Resonance Safety Margin percentage."""
        return abs(f_n - f_excitation) / f_n * 100
    
    @staticmethod
    def s_deg(K_damaged: float, K_intact: float) -> float:
        """Stiffness Degradation Index."""
        if K_intact <= 0:
            return 1.0
        return 1 - K_damaged / K_intact
    
    @staticmethod
    def fatigue_mae(predicted: np.ndarray, measured: np.ndarray) -> float:
        """Mean absolute error for fatigue damage prediction."""
        return np.mean(np.abs(predicted - measured))
    
    @staticmethod
    def detection_rate(tp: int, fn: int) -> float:
        """Detection rate = TP / (TP + FN)"""
        return tp / (tp + fn) if (tp + fn) > 0 else 0
