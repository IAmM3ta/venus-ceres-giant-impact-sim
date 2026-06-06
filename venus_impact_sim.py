import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt
import json
from datetime import datetime

# Constants
G = 6.67430e-11
M_VENUS = 4.867e24
R_VENUS = 6.0518e6
RHO_VENUS = 5240
I_VENUS = 0.4 * M_VENUS * R_VENUS**2  # approximate
OMEGA_VENUS = -2 * np.pi / (243.025 * 86400)  # retrograde

M_CERES = 9.383e20
R_CERES = 4.73e5
RHO_CERES = 2160

def impact_sim(v_imp_km_s=10.0, angle_deg=45.0, n_steps=500):
    v = v_imp_km_s * 1000
    theta = np.deg2rad(angle_deg)
    
    E_kin = 0.5 * M_CERES * v**2
    b = R_VENUS * np.sin(theta)
    L_transfer = M_CERES * v * b * np.cos(theta)  # improved
    
    omega_new = OMEGA_VENUS + L_transfer / I_VENUS
    period_new_sec = 2 * np.pi / np.abs(omega_new)
    period_new_hr = period_new_sec / 3600
    
    # Crater scaling (gravity regime, approximate Collins/Melosh)
    g = G * M_VENUS / R_VENUS**2
    D_tc = 1.161 * (E_kin / (RHO_VENUS * g)) ** (0.22) * (R_VENUS / 1e3) ** 0.13  # rough km adjustment
    crater_diam_km = D_tc * 1.3  # simple final
    
    # Obliquity estimate
    delta_obl = np.rad2deg(np.arctan2(L_transfer, I_VENUS * np.abs(OMEGA_VENUS)))
    
    # Damping
    def damping(t, y, tau=3e16):  # ~1 Gyr
        return -y / tau
    t_span = np.linspace(0, 1e17, n_steps)  # long term
    sol = solve_ivp(damping, [t_span[0], t_span[-1]], [omega_new], t_eval=t_span, rtol=1e-6)
    periods_long_hr = 2 * np.pi / np.abs(sol.y[0]) / 3600
    
    results = {
        'timestamp': datetime.now().isoformat(),
        'velocity_km_s': v_imp_km_s,
        'angle_deg': angle_deg,
        'energy_J': E_kin,
        'crater_diam_km': float(crater_diam_km),
        'period_hr': float(period_new_hr),
        'delta_obliquity_deg': float(delta_obl),
        'long_term_periods_hr': periods_long_hr.tolist()[:100]  # sample
    }
    return results

if __name__ == "__main__":
    results = []
    for v in [10, 50]:
        for ang in [15, 30, 90]:
            res = impact_sim(v, ang)
            results.append(res)
            print(json.dumps(res, indent=2))
    
    with open('impact_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    print('Simulation complete. Results saved.')