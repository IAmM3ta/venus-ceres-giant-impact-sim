# Venus-Ceres Giant Impact Simulator

Realistic first-principles simulator for planetary giant impacts. Implements angular momentum conservation, gravity-regime crater scaling (Collins/Melosh-inspired), post-impact spin evolution with tidal damping.

## Features
- Parameter sweeps for velocity, impact angle
- Spin period and obliquity changes
- Long-term damping via numerical integration
- JSON output for analysis

## Dependencies
`numpy scipy matplotlib`

## Usage
```bash
python venus_impact_sim.py
```

## Enhancements
- Integrate WoMa/SEAGen for differentiated bodies
- Add PySPH for full hydro
- Rebound N-body for orbital dynamics
- Compare to recent Venus giant impact papers (Bussmann et al. 2025)

Open for contributions. Aligns with open-source planetary science.