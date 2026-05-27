"""Canonical parameter registry for TOWER-CORE v1.0.0."""

from dataclasses import dataclass


@dataclass
class TowerConstants:
    """Canonical parameters from validation."""
    
    # Safety thresholds
    TSII_STEADY: float = 0.90
    TSII_WARN: float = 0.75
    TSII_CRIT: float = 0.65
    F_STAB_MIN: float = 1.50
    DAMAGE_LIMIT: float = 0.80
    DAMAGE_CRIT: float = 1.00
    NFS_WARN: float = 5.0
    NFS_CRIT: float = 10.0
    RSM_MIN: float = 10.0
    THETA_STAB_MAX: float = 0.10
    
    # TSII weights
    W_STIFFNESS: float = 0.40
    W_STABILITY: float = 0.35
    W_FATIGUE: float = 0.25
    
    # Environmental constants
    RHO_AIR: float = 1.225  # kg/m³
    G: float = 9.81  # m/s²
    
    # Wind parameters
    STRUHAL_NUMBER: float = 0.2
    TERRAIN_CATEGORY: str = "B"
    
    # Material defaults
    E_STEEL: float = 200e9  # Pa
    RHO_STEEL: float = 7850  # kg/m³
    YIELD_STRENGTH_MPa: float = 350
    
    # Numerical parameters
    SAMPLING_RATE: int = 100  # Hz
    FREQUENCY_RESOLUTION: float = 0.01  # Hz
    
    # Performance metrics
    MEAN_TSII_ACCURACY: float = 0.0283  # ±2.83%
    FREQUENCY_DETECTION: float = 0.954  # 95.4%
    MEAN_FATIGUE_MAE: float = 0.0237  # 2.37%
    MEAN_F_STAB_ERROR: float = 0.039  # ±3.9%


CONSTANTS = TowerConstants()
