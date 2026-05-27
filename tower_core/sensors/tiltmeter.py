"""Foundation tiltmeter sensor handler."""

import numpy as np
from datetime import datetime


class Tiltmeter:
    """Foundation tilt and settlement monitoring."""
    
    def __init__(self, sensor_id: str):
        self.sensor_id = sensor_id
        self.baseline_tilt = 0.0
        self.readings = []
        
    def read(self) -> dict:
        """Simulate tiltmeter reading."""
        tilt = self.baseline_tilt + np.random.randn() * 0.01
        return {
            "timestamp": datetime.now().isoformat(),
            "tilt_degrees": max(-5, min(5, tilt)),
            "sensor_id": self.sensor_id
        }
    
    def set_baseline(self, tilt_degrees: float):
        """Set baseline tilt."""
        self.baseline_tilt = tilt_degrees
    
    def settlement_from_tilt(self, tilt_rad: float, height: float) -> float:
        """δ = h·tan(θ)"""
        return height * np.tan(tilt_rad)
    
    def is_excessive(self, tilt_degrees: float, limit: float = 1.0) -> bool:
        """Check if tilt exceeds limit."""
        return abs(tilt_degrees) > limit
