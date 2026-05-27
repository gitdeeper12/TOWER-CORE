"""3D ultrasonic anemometer interface."""

import numpy as np
from datetime import datetime


class Anemometer:
    """3D ultrasonic wind monitor."""
    
    SAMPLING_RATE = 10  # Hz
    
    def __init__(self, sensor_id: str):
        self.sensor_id = sensor_id
        self.readings = []
        
    def read(self) -> dict:
        """Simulate anemometer reading."""
        wind_speed = 5 + np.random.randn() * 2
        wind_dir = np.random.uniform(0, 360)
        return {
            "timestamp": datetime.now().isoformat(),
            "speed_mps": max(0, wind_speed),
            "direction_deg": wind_dir,
            "gust_mps": wind_speed * 1.5,
            "sensor_id": self.sensor_id
        }
    
    def uvw_components(self, speed: float, direction_deg: float) -> tuple:
        """Convert wind speed/direction to u,v,w components."""
        rad = np.radians(direction_deg)
        u = speed * np.cos(rad)
        v = speed * np.sin(rad)
        w = 0.1 * speed  # Vertical component
        return u, v, w
    
    def turbulence_intensity(self, wind_speeds: np.ndarray) -> float:
        """I_u = σ_u / V_mean"""
        if len(wind_speeds) < 2:
            return 0.0
        return np.std(wind_speeds) / np.mean(wind_speeds)
    
    def peak_gust(self, wind_speeds: np.ndarray, dt: float = 3.0) -> float:
        """Peak 3-second gust."""
        window = int(3.0 / dt)
        if len(wind_speeds) < window:
            return np.max(wind_speeds)
        gusts = np.convolve(wind_speeds, np.ones(window)/window, mode='valid')
        return np.max(gusts)
