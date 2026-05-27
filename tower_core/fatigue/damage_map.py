"""Spatial fatigue damage distribution mapping."""

import numpy as np


class DamageMap:
    """Spatial visualization of fatigue damage distribution."""
    
    def __init__(self, n_points: int = 50):
        self.n_points = n_points
        
    def create_damage_profile(self, damages: list, positions: list) -> np.ndarray:
        """Create damage profile along tower height."""
        profile = np.interp(
            np.linspace(min(positions), max(positions), self.n_points),
            positions, damages
        )
        return profile
    
    def find_hot_spots(self, damages: list, threshold: float = 0.5) -> list:
        """Find locations with damage above threshold."""
        return [i for i, d in enumerate(damages) if d >= threshold]
    
    def damage_gradient(self, damage_profile: np.ndarray, height: np.ndarray) -> np.ndarray:
        """Compute damage gradient along tower."""
        return np.gradient(damage_profile, height)
    
    def critical_detail(self, damages: dict) -> str:
        """Return critical detail with maximum damage."""
        return max(damages, key=damages.get)
    
    def get_damage_statistics(self, damages: list) -> dict:
        """Compute damage statistics."""
        return {
            "max": max(damages),
            "min": min(damages),
            "mean": np.mean(damages),
            "std": np.std(damages),
            "p95": np.percentile(damages, 95)
        }
