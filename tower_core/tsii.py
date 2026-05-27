"""TSII composite index and governance logic."""

from dataclasses import dataclass
from enum import Enum


class SafetySignal(Enum):
    STEADY_STATE = "🟢 STEADY STATE"
    MONITORING_PHASE_1 = "🟠 MONITORING PHASE 1"
    MITIGATION_PHASE_2 = "🟠 MITIGATION PHASE 2"
    CRITICAL_BREACH = "🔴 CRITICAL BREACH"


@dataclass
class TSII:
    """Tower Structural Integrity Index calculator."""
    
    TSII_STEADY = 0.90
    TSII_WARN = 0.75
    TSII_CRIT = 0.65
    F_STAB_MIN = 1.50
    DAMAGE_LIMIT = 0.80
    NFS_WARN = 5.0
    
    @classmethod
    def compute(cls, s_deg: float, f_stability: float, fatigue_damage: float) -> float:
        """TSII = 0.40·(1-S_deg) + 0.35·(F_stab/1.50) + 0.25·(1-D_fatigue)"""
        term1 = 0.40 * (1 - min(s_deg, 1.0))
        term2 = 0.35 * (f_stability / cls.F_STAB_MIN)
        term3 = 0.25 * (1 - min(fatigue_damage / cls.DAMAGE_LIMIT, 1.0))
        return term1 + term2 + term3
    
    @classmethod
    def classify(cls, tsii: float) -> tuple:
        """Classify safety status based on TSII thresholds.
        
        Returns:
            passed: bool - True if safe, False if critical
            signal: SafetySignal - The safety signal
            message: str - Description of the status
        """
        if tsii >= cls.TSII_STEADY:
            return True, SafetySignal.STEADY_STATE, "Normal operation"
        elif tsii >= cls.TSII_WARN:
            return True, SafetySignal.MONITORING_PHASE_1, "Enhanced monitoring required"
        elif tsii >= cls.TSII_CRIT:
            return False, SafetySignal.MITIGATION_PHASE_2, "Load restriction required"
        else:
            return False, SafetySignal.CRITICAL_BREACH, "Immediate shutdown required"
