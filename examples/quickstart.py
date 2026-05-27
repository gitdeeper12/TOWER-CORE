#!/usr/bin/env python3
"""Quick start example for TOWER-CORE."""

from tower_core import TowerCoreAssessor


def main():
    print("=" * 50)
    print("TOWER-CORE Quick Start Example")
    print("=" * 50)
    
    assessor = TowerCoreAssessor(
        tower_config="configs/lattice_120m.yaml",
        sensor_stream="live"
    )
    
    result = assessor.evaluate()
    
    print(f"\n📊 Results:")
    print(f"  TSII: {result.tsii:.3f}")
    print(f"  Safety Signal: {result.signal.value}")
    print(f"  NFS: {result.nfs:.1f}%")
    print(f"  Fatigue Damage: {result.fatigue_damage_max:.2f}")
    print(f"  F_stability: {result.f_stability:.2f}")
    print(f"  S_deg: {result.s_deg_global:.3f}")
    print(f"  Governance Level: {result.governance_level}")


if __name__ == "__main__":
    main()
