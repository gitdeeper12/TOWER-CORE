"""Tower geometry and material definitions."""

from dataclasses import dataclass


@dataclass
class TowerConfig:
    """Tower configuration parameters."""
    name: str
    height_m: float
    type: str
    f0_hz: float
    mass_kg: float
    stiffness_Nm: float
    terrain: str


class TowerConfigs:
    """Predefined tower configurations."""
    
    GUYED_MAST = TowerConfig(
        name="V1_GuyedMast",
        height_m=120.0,
        type="guyed",
        f0_hz=0.85,
        mass_kg=50000,
        stiffness_Nm=1.2e9,
        terrain="B"
    )
    
    LATTICE_TOWER = TowerConfig(
        name="V2_LatticeTower",
        height_m=100.0,
        type="lattice",
        f0_hz=1.20,
        mass_kg=35000,
        stiffness_Nm=2.5e9,
        terrain="C"
    )
    
    MONOPOLE = TowerConfig(
        name="V3_Monopole",
        height_m=60.0,
        type="monopole",
        f0_hz=0.95,
        mass_kg=25000,
        stiffness_Nm=1.8e9,
        terrain="B"
    )
    
    @classmethod
    def get_all(cls):
        return [cls.GUYED_MAST, cls.LATTICE_TOWER, cls.MONOPOLE]
    
    @classmethod
    def get_by_name(cls, name: str):
        towers = {
            "V1_GuyedMast": cls.GUYED_MAST,
            "V2_LatticeTower": cls.LATTICE_TOWER,
            "V3_Monopole": cls.MONOPOLE,
        }
        return towers.get(name, cls.GUYED_MAST)
