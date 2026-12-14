"""
Grid-Tied LCL Filter Weak-Grid Resonance Shift Calculator
=========================================================
Worked 100 kW, 400 V, 50 Hz example from:
https://yasser-engineering.com/lcl-filter-design/
Interactive browser designer:
https://yasser-engineering.com/tools/lcl-filter-designer/

License: MIT
Author: Mohamed Yasser El Mekadem (ORCID: 0009-0009-9745-8483)
"""

import math


def lcl_resonance_hz(l1_h: float, l2_total_h: float, cf_f: float) -> float:
    omega_res = math.sqrt((l1_h + l2_total_h) / (l1_h * l2_total_h * cf_f))
    return omega_res / (2.0 * math.pi)


def grid_inductance_h(v_ll_v: float, p_rated_w: float, f_grid_hz: float, scr: float) -> float:
    z_base = (v_ll_v ** 2) / p_rated_w
    x_grid = z_base / scr
    return x_grid / (2.0 * math.pi * f_grid_hz)


def analyze_lcl(
    p_rated_w: float = 100e3,
    v_ll_v: float = 400.0,
    f_grid_hz: float = 50.0,
    f_sw_hz: float = 10e3,
    double_update: bool = True,
    l1_uh: float = 208.0,
    cf_uf: float = 99.5,
    l2_uh: float = 90.2,
    scr_values=(100, 50, 20, 10),
) -> None:
    l1, cf, l2 = l1_uh * 1e-6, cf_uf * 1e-6, l2_uh * 1e-6
    f_s = (2.0 * f_sw_hz) if double_update else f_sw_hz
    f_crit = f_s / 6.0
    print(f"Stiff-grid resonance (Lg = 0): f_res = {lcl_resonance_hz(l1, l2, cf)/1e3:.2f} kHz (f_s/6 = {f_crit/1e3:.2f} kHz)")
    for scr in scr_values:
        lg = grid_inductance_h(v_ll_v, p_rated_w, f_grid_hz, scr)
        f_res = lcl_resonance_hz(l1, l2 + lg, cf)
        print(f"SCR={scr:>3}: Lg={lg*1e6:5.1f} uH | L2+Lg={(l2+lg)*1e6:5.1f} uH | f_res={f_res/1e3:.2f} kHz")


if __name__ == "__main__":
    analyze_lcl()
