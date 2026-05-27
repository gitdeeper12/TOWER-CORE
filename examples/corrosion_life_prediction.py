#!/usr/bin/env python3
"""Corrosion remaining life prediction demo."""

from tower_core.degradation import CorrosionModel, RemainingLife


def main():
    print("=" * 50)
    print("TOWER-CORE Corrosion Life Prediction")
    print("=" * 50)
    
    # Corrosion model for C3 environment
    corrosion = CorrosionModel(category="C3")
    remaining = RemainingLife()
    
    # Current thickness loss after 10 years
    thickness_loss = corrosion.thickness_loss(10)
    print(f"Thickness loss after 10 years: {thickness_loss:.2f} mm")
    
    # Remaining life to minimum thickness
    D_original = 100.0  # mm
    D_min = 90.0  # mm
    delta_crit = (D_original - D_min) * 1000  # mm
    life_remaining = remaining.corrosion_remaining(thickness_loss, 0.3)
    print(f"Estimated remaining life: {life_remaining:.1f} years")
    
    # Mass loss
    area = 1.0  # m²
    mass_loss = corrosion.mass_loss(area, 10)
    print(f"Mass loss after 10 years: {mass_loss:.2f} kg")
    
    # Stiffness reduction
    D_remaining = D_original - thickness_loss / 1000
    I_ratio = (D_remaining / D_original)**4
    print(f"Stiffness reduction: {I_ratio:.2f} (I/I₀)")


if __name__ == "__main__":
    main()
