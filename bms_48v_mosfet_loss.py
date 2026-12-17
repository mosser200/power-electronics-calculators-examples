"""
48 V BMS Back-to-Back MOSFET Conduction Loss & Short-Circuit Spike Calculator
=============================================================================
Companion open-source script for:
https://yasser-engineering.com/48v-bms/
https://yasser-engineering.com/tools/

License: MIT
Author: Mohamed Yasser El Mekadem (ORCID: 0009-0009-9745-8483)
"""


def analyze_48v_power_stage(
    i_cont_a: float = 200.0,
    r_ds_on_hot_mohm: float = 1.0,
    n_parallel_per_dir: int = 4,
    r_shunt_mohm: float = 0.25,
    l_cable_uh: float = 1.0,
    i_fault_a: float = 2000.0,
    t_off_us: float = 10.0,
) -> dict:
    r_dir_ohm = (r_ds_on_hot_mohm * 1e-3) / n_parallel_per_dir
    r_total_ohm = 2.0 * r_dir_ohm
    p_switch_w = (i_cont_a ** 2) * r_total_ohm
    r_shunt_ohm = r_shunt_mohm * 1e-3
    p_shunt_w = (i_cont_a ** 2) * r_shunt_ohm
    v_shunt_mv = i_cont_a * r_shunt_ohm * 1e3
    v_spike_v = (l_cable_uh * 1e-6) * (i_fault_a / (t_off_us * 1e-6))
    e_inductive_j = 0.5 * (l_cable_uh * 1e-6) * (i_fault_a ** 2)
    return {
        "r_per_direction_mohm": round(r_dir_ohm * 1e3, 3),
        "r_total_series_mohm": round(r_total_ohm * 1e3, 3),
        "p_switch_w": round(p_switch_w, 2),
        "p_shunt_w": round(p_shunt_w, 2),
        "v_shunt_mv": round(v_shunt_mv, 1),
        "v_inductive_spike_unclamped_v": round(v_spike_v, 1),
        "e_cable_inductance_j": round(e_inductive_j, 3),
    }


if __name__ == "__main__":
    for k, v in analyze_48v_power_stage().items():
        print(f"  {k}: {v}")
