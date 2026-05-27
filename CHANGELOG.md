# Changelog

All notable changes to TOWER-CORE (Structural Integrity Assessment Framework for Vertical Tower Systems) will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.0.0] - 2026-05-26

### 🎉 Release: TOWER-CORE v1.0.0

**A Critical Framework for Structural Integrity Assessment, Dynamic Stability Monitoring, and Safety Governance in Vertical Tower Systems**

**Domain: Structural Safety & Reliability Engineering · Series: TOWER-SAFETY-01**

---

### ✨ Added

#### Core Modules (3 Modules)

| Module | Name | Description |
|--------|------|-------------|
| **DFMM** | Dynamic Frequency Monitoring Module | SSI-COV modal identification, natural frequency tracking, resonance safety margin |
| **SJFAM** | Structural Joint Fatigue Assessment Module | Rainflow cycle counting, Palmgren-Miner damage accumulation, hot-spot stress |
| **GSOAM** | Global Stability and Overturning Assessment Module | Gust response factor, P-delta effect, guyed mast analysis |

#### Mathematical Formulations (6 Core Equations)

| # | Component | Formula | Description |
|---|-----------|---------|-------------|
| 1 | Frequency Shift (DFMM) | f_n(P) = f₀·√(1 - P/P_cr) | Natural frequency under axial load |
| 2 | Wind Load Distribution | F_wind(z,t) = 0.5·ρ·C_d·A(z)·[V_mean(z) + v_turb(z,t)]² | Dynamic wind load |
| 3 | Fatigue Damage (SJFAM) | D_fatigue(t) = Σ_i n_i(t)/N_i(Δσ_i) | Palmgren-Miner accumulation |
| 4 | Overturning Stability (GSOAM) | F_stability = M_restoring / (M_wind + M_operational) | Dynamic stability factor |
| 5 | Stiffness Degradation | S_deg = 1 - (K_damaged / K_intact) | Corrosion + fatigue damage |
| 6 | Tower Structural Integrity Index | TSII = 0.40·(1-S_deg) + 0.35·(F_stab/1.50) + 0.25·(1-D_fatigue) | Composite safety metric |

#### Validation Results (3 Canonical Scenarios)

| Case | Tower Type | TSII Accuracy | Frequency Detection | Fatigue MAE | F_stab Error |
|------|------------|---------------|---------------------|-------------|--------------|
| V1 | Guyed telecom mast — storm events | ±2.8% | 95.1% | 2.4% | ±4.1% |
| V2 | Lattice tower — fatigue forensics | ±3.2% | 94.8% | 2.9% | N/A |
| V3 | Monopole scale model — progressive | ±2.5% | 96.3% | 1.8% | ±3.7% |
| **Mean** | — | **±2.83%** | **95.4%** | **2.37%** | **±3.9%** |

#### Governance Decision Thresholds

| Signal | Condition | Action | Level |
|--------|-----------|--------|-------|
| 🟢 **STEADY STATE** | TSII ≥ 0.90 | Normal operation — continuous monitoring | None |
| 🟠 **MONITORING PHASE 1** | 0.75 ≤ TSII < 0.90 | Enhanced monitoring frequency; targeted inspection | Level 1 |
| 🟠 **MITIGATION PHASE 2** | 0.65 ≤ TSII < 0.75 | Operational load restriction; immediate structural review | Level 2 |
| 🔴 **CRITICAL BREACH** | TSII < 0.65 | Immediate shutdown; proximity zone evacuation; emergency assessment | Stop |

---

### 📊 Statistics

| Metric | Value |
|--------|-------|
| **TOWER-CORE Version** | 1.0.0 |
| **Release Date** | May 26, 2026 |
| **DOI** | 10.5281/zenodo.20394041 |
| **Series** | TOWER-SAFETY-01 |
| **Mean TSII Accuracy** | ±2.83% |
| **Frequency Detection Rate** | 95.4% |
| **Mean Fatigue MAE** | 2.37% |
| **Mean F_stability Error** | ±3.9% |
| **TSII Warning Lead Time** | 24-48 hours |
| **Unit Tests** | 36/36 Passing |

---

### 🔗 Links

| Platform | Link |
|----------|------|
| **GitHub** | https://github.com/gitdeeper12/TOWER-CORE |
| **GitLab** | https://gitlab.com/gitdeeper12/TOWER-CORE |
| **PyPI** | https://pypi.org/project/tower-core-engine |
| **Zenodo** | https://doi.org/10.5281/zenodo.20394041 |
| **Netlify** | https://tower-core.netlify.app |
| **ORCID** | https://orcid.org/0009-0003-8903-0029 |

---

*Part of the Structural Safety & Reliability Engineering research domain*

> *"Structural integrity in a vertical tower is not a property frozen at commissioning — it is a continuously evolving state requiring continuous quantitative assessment."*

---

## [Previous Versions]

### v0.1 - v0.9 (Pre-release)
- Initial conceptual foundations
- DFMM SSI-COV modal identification development
- SJFAM rainflow + Palmgren-Miner implementation
- GSOAM gust response factor validation
- TSII composite index calibration
