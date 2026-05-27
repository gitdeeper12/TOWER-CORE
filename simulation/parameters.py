"""Canonical parameter registry for TOWER-CORE v1.0.0."""

from dataclasses import dataclass


@dataclass
class BenchmarkParameters:
    """Canonical parameters from validation."""
    
    # Safety thresholds
    TSII_STEADY: float = 0.90
    TSII_WARN: float = 0.75
    TSII_CRIT: float = 0.65
    F_STAB_MIN: float = 1.50
    DAMAGE_LIMIT: float = 0.80
    NFS_WARN: float = 5.0
    
    # TSII weights
    W_STIFFNESS: float = 0.40
    W_STABILITY: float = 0.35
    W_FATIGUE: float = 0.25
    
    # Performance metrics (from Table)
    MEAN_TSII_ACCURACY: float = 0.0283  # ±2.83%
    FREQUENCY_DETECTION: float = 0.954  # 95.4%
    MEAN_FATIGUE_MAE: float = 0.0237  # 2.37%
    MEAN_F_STAB_ERROR: float = 0.039  # ±3.9%
    
    # Numerical parameters
    SAMPLING_RATE: int = 100  # Hz
    FREQUENCY_RESOLUTION: float = 0.01  # Hz
    FFT_SIZE: int = 4096
    
    # Fatigue parameters
    DEFAULT_FATIGUE_CLASS: str = "FAT90"
    HOT_SPOT_DISTANCES_MM: list = None
    
    def __post_init__(self):
        if self.HOT_SPOT_DISTANCES_MM is None:
            self.HOT_SPOT_DISTANCES_MM = [4, 8, 12]
    
    @property
    def fatigue_classes(self) -> list:
        return ["FAT90", "FAT100", "FAT125", "FAT140", "FAT160"]


BENCHMARK_PARAMS = BenchmarkParameters()
