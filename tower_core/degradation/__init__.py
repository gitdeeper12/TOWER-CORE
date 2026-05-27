"""Stiffness degradation modeling for TOWER-CORE.

Components:
- Stiffness degradation index S_deg
- ISO 9224 corrosion rate model
- Remaining life prediction
- Chaboche continuum damage mechanics
"""

from .sdeg import StiffnessDegradation
from .corrosion import CorrosionModel
from .remaining_life import RemainingLife
from .chaboche import ChabocheDamage

__all__ = ["StiffnessDegradation", "CorrosionModel", "RemainingLife", "ChabocheDamage"]
