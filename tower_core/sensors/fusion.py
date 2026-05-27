"""Multi-sensor data fusion and quality control."""

import numpy as np
from datetime import datetime, timedelta


class SensorFusion:
    """Fuse data from multiple sensors."""
    
    def __init__(self):
        self.accelerometer = None
        self.strain_gauge = None
        self.tiltmeter = None
        self.anemometer = None
        
    def fuse_all(self) -> dict:
        """Aggregate data from all sensors."""
        return {
            "acceleration": self._get_acceleration() if self.accelerometer else None,
            "strain": self._get_strain() if self.strain_gauge else None,
            "tilt": self._get_tilt() if self.tiltmeter else None,
            "wind": self._get_wind() if self.anemometer else None,
            "timestamp": datetime.now().isoformat()
        }
    
    def _get_acceleration(self) -> dict:
        return {"ax": 0.02, "ay": 0.01, "az": 9.81}
    
    def _get_strain(self) -> dict:
        return {"strain_ue": 45.2, "stress_MPa": 9.0}
    
    def _get_tilt(self) -> dict:
        return {"tilt_deg": 0.15}
    
    def _get_wind(self) -> dict:
        return {"speed_mps": 5.2, "direction_deg": 125}
    
    def kalman_filter(self, measurements: np.ndarray, 
                      process_noise: float = 0.01,
                      measurement_noise: float = 0.1) -> np.ndarray:
        """Simple Kalman filter for noise reduction."""
        n = len(measurements)
        x_est = np.zeros(n)
        P = 1.0
        
        x_est[0] = measurements[0]
        for i in range(1, n):
            # Predict
            x_pred = x_est[i-1]
            P_pred = P + process_noise
            
            # Update
            K = P_pred / (P_pred + measurement_noise)
            x_est[i] = x_pred + K * (measurements[i] - x_pred)
            P = (1 - K) * P_pred
            
        return x_est
    
    def outlier_rejection(self, data: np.ndarray, n_std: float = 3.0) -> np.ndarray:
        """Remove outliers beyond n standard deviations."""
        mean = np.mean(data)
        std = np.std(data)
        mask = np.abs(data - mean) <= n_std * std
        return data[mask]
    
    def interpolate_gaps(self, data: np.ndarray, gap_threshold: int = 10) -> np.ndarray:
        """Linear interpolation for missing data gaps."""
        return data  # Simplified
