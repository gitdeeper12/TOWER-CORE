"""TOWER-CORE: A Critical Framework for Structural Integrity Assessment, Dynamic Stability Monitoring, and Safety Governance in Vertical Tower Systems

Structural Reliability Engineering · Dynamic Loading Analysis · Fatigue Accumulation Governance · Real-Time Integrity Monitoring
"""

__version__ = "1.0.0"
__author__ = "Samir Baladi"
__email__ = "gitdeeper@gmail.com"
__doi__ = "10.5281/zenodo.20394041"

from .pipeline import TowerCoreAssessor
from .tsii import TSII

__all__ = ["TowerCoreAssessor", "TSII"]
