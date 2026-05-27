"""Wind, fatigue, and stability loading scenarios."""

import numpy as np
from dataclasses import dataclass


@dataclass
class WindScenario:
    """Wind loading scenario."""
    name: str
    V_ref_mps: float
    turbulence_intensity: float
    duration_hours: float


@dataclass
class FatigueScenario:
    """Fatigue loading scenario."""
    name: str
    stress_amplitude_MPa: float
    cycles_per_hour: float
    duration_hours: float


class LoadingScenarios:
    """Predefined loading scenarios."""
    
    # Wind scenarios
    NORMAL_OPERATION = WindScenario(
        name="Normal",
        V_ref_mps=15.0,
        turbulence_intensity=0.15,
        duration_hours=8760
    )
    
    STORM_EVENT = WindScenario(
        name="Storm",
        V_ref_mps=35.0,
        turbulence_intensity=0.25,
        duration_hours=24
    )
    
    EXTREME_GUST = WindScenario(
        name="ExtremeGust",
        V_ref_mps=45.0,
        turbulence_intensity=0.30,
        duration_hours=3
    )
    
    # Fatigue scenarios
    HIGH_CYCLE_FATIGUE = FatigueScenario(
        name="HighCycle",
        stress_amplitude_MPa=50.0,
        cycles_per_hour=1000,
        duration_hours=8760
    )
    
    LOW_CYCLE_FATIGUE = FatigueScenario(
        name="LowCycle",
        stress_amplitude_MPa=150.0,
        cycles_per_hour=10,
        duration_hours=100
    )
    
    @classmethod
    def get_wind_scenarios(cls):
        return [cls.NORMAL_OPERATION, cls.STORM_EVENT, cls.EXTREME_GUST]
    
    @classmethod
    def get_fatigue_scenarios(cls):
        return [cls.HIGH_CYCLE_FATIGUE, cls.LOW_CYCLE_FATIGUE]
