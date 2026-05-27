"""Vibrating-wire strain gauge sensor handler."""

import numpy as np
from datetime import datetime


class StrainGauge:
    """Strain gauge for structural stress monitoring."""
    
    def __init__(self, sensor_id: str, E: float = 200e9):
        self.sensor_id = sensor_id
        self.E = E  # Young's modulus (Pa)
        self.readings = []
        
    def read(self) -> dict:
        """Simulate strain gauge reading."""
        strain = np.random.randn() * 50e-6  # microstrain
        return {
            "timestamp": datetime.now().isoformat(),
            "strain_ue": strain * 1e6,
            "stress_MPa": strain * self.E / 1e6,
            "sensor_id": self.sensor_id
        }
    
    def compute_stress(self, strain_ue: float) -> float:
        """σ = E·ε"""
        return strain_ue * 1e-6 * self.E / 1e6  # MPa
    
    def detect_yield(self, stress_MPa: float, yield_strength: float = 350) -> bool:
        """Check if stress exceeds yield strength."""
        return stress_MPa > yield_strength
    
    def fatigue_count(self, stress_history: np.ndarray) -> int:
        """Count fatigue cycles (simplified rainflow)."""
        return len(stress_history) // 2
