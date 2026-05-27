"""Input validation and safety bounds checking."""

import numpy as np


class InputValidator:
    """Validate tower and environmental parameters."""
    
    HEIGHT_RANGE = (10, 500)  # meters
    FREQUENCY_RANGE = (0.1, 10)  # Hz
    DAMAGE_RANGE = (0, 1)
    TSII_RANGE = (0, 1)
    STABILITY_RANGE = (0, 5)
    
    @classmethod
    def validate_height(cls, height: float) -> float:
        if height < cls.HEIGHT_RANGE[0] or height > cls.HEIGHT_RANGE[1]:
            raise ValueError(f"Height {height}m out of range {cls.HEIGHT_RANGE}")
        return height
    
    @classmethod
    def validate_frequency(cls, f: float) -> float:
        if f < cls.FREQUENCY_RANGE[0] or f > cls.FREQUENCY_RANGE[1]:
            raise ValueError(f"Frequency {f}Hz out of range {cls.FREQUENCY_RANGE}")
        return f
    
    @classmethod
    def validate_damage(cls, d: float) -> float:
        if d < cls.DAMAGE_RANGE[0] or d > cls.DAMAGE_RANGE[1]:
            raise ValueError(f"Damage {d} out of range {cls.DAMAGE_RANGE}")
        return d
    
    @classmethod
    def validate_tsii(cls, tsii: float) -> float:
        if tsii < cls.TSII_RANGE[0] or tsii > cls.TSII_RANGE[1]:
            raise ValueError(f"TSII {tsii} out of range {cls.TSII_RANGE}")
        return tsii
    
    @classmethod
    def validate_positive(cls, value: float, name: str) -> float:
        if value <= 0:
            raise ValueError(f"{name} must be positive, got {value}")
        return value
    
    @classmethod
    def validate_percentage(cls, pct: float, name: str) -> float:
        if pct < 0 or pct > 100:
            raise ValueError(f"{name} must be between 0-100%, got {pct}")
        return pct
