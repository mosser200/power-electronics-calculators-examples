"""
High-Voltage Battery Precharge RK4 Solver
=========================================
Solves the nonlinear DC-link precharge differential equation:
    C * dv/dt = (V_bat - v) / R_pre - v / R_bleed - P_aux(v) / v

Companion open-source script for:
https://yasser-engineering.com/tools/precharge-calculator/

License: MIT
Author: Mohamed Yasser El Mekadem (ORCID: 0009-0009-9745-8483)
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class PrechargeParams:
    v_bat: float = 800.0
    c_bus: float = 2.0e-3
    r_pre: float = 50.0
    r_bleed: Optional[float] = 50e3
    p_aux: float = 0.0
    v_aux_on: float = 400.0
    v_close_ratio: float = 0.95
    t_max: float = 1.0
    dt: float = 1.0e-4


def dv_dt(v: float, p: PrechargeParams) -> float:
    i_pre = (p.v_bat - v) / p.r_pre
    i_bleed = (v / p.r_bleed) if (p.r_bleed and p.r_bleed > 0) else 0.0
    i_aux = (p.p_aux / v) if (p.p_aux > 0 and v >= p.v_aux_on and v > 1.0) else 0.0
    return (i_pre - i_bleed - i_aux) / p.c_bus


def simulate_precharge(p: PrechargeParams) -> dict:
    v = 0.0
    t = 0.0
    e_resistor = 0.0
    v_target = p.v_bat * p.v_close_ratio
    t_close = None
    i_peak = p.v_bat / p.r_pre
    p_peak = (p.v_bat ** 2) / p.r_pre

    steps = int(p.t_max / p.dt)
    for _ in range(steps):
        k1 = dv_dt(v, p)
        k2 = dv_dt(max(0.0, v + 0.5 * p.dt * k1), p)
        k3 = dv_dt(max(0.0, v + 0.5 * p.dt * k2), p)
        k4 = dv_dt(max(0.0, v + p.dt * k3), p)

        v_next = max(0.0, v + (p.dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4))
        v_mid = 0.5 * (v + v_next)
        i_res = (p.v_bat - v_mid) / p.r_pre
        e_resistor += (i_res ** 2) * p.r_pre * p.dt

        v = v_next
        t += p.dt

        if t_close is None and v >= v_target:
            t_close = t
            break

    e_no_load = 0.5 * p.c_bus * (p.v_bat ** 2)
    e_short_circuit = ((p.v_bat ** 2) / p.r_pre) * p.t_max

    return {
        "reached_threshold": t_close is not None,
        "t_close_ms": round(t_close * 1e3, 2) if t_close is not None else None,
        "v_final_v": round(v, 2),
        "v_target_v": round(v_target, 2),
        "i_peak_a": round(i_peak, 2),
        "p_peak_w": round(p_peak, 1),
        "e_resistor_j": round(e_resistor, 2),
        "e_no_load_j": round(e_no_load, 2),
        "e_short_circuit_timeout_j": round(e_short_circuit, 1),
    }


if __name__ == "__main__":
    print("=== Case 1: No Auxiliary Load (800 V, 2 mF, 50 Ohm) ===")
    for k, val in simulate_precharge(PrechargeParams(p_aux=0.0)).items():
        print(f"  {k}: {val}")

    print("\n=== Case 2: Auxiliary DC-DC Wakes Up at 400 V (3.5 kW -> Stall) ===")
    for k, val in simulate_precharge(PrechargeParams(p_aux=3500.0, v_aux_on=400.0)).items():
        print(f"  {k}: {val}")
