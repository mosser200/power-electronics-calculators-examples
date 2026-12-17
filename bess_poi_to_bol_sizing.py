"""
Utility-Scale LFP BESS Energy Sizing (POI to BOL) & PCS Apparent Power
======================================================================
Worked 100 MW / 400 MWh (4 h) benchmark from:
https://yasser-engineering.com/bess-design/
Interactive browser calculator:
https://yasser-engineering.com/tools/bess-sizing-calculator/

License: MIT
Author: Mohamed Yasser El Mekadem (ORCID: 0009-0009-9745-8483)
"""

import math


def size_bess(
    p_poi_mw: float = 100.0,
    duration_h: float = 4.0,
    eta_dc_to_poi: float = 0.965,
    soc_window: float = 0.95,
    soh_min: float = 0.80,
    power_factor: float = 0.95,
    container_mwh: float = 5.0,
) -> dict:
    e_poi = p_poi_mw * duration_h
    e_after_conv = e_poi / eta_dc_to_poi
    e_after_soc = e_after_conv / soc_window
    e_bol = e_after_soc / soh_min
    s_pcs_mva = p_poi_mw / power_factor
    q_mvar = math.sqrt(max(0.0, s_pcs_mva ** 2 - p_poi_mw ** 2))
    return {
        "e_poi_mwh": round(e_poi, 1),
        "add_conversion_mwh": round(e_after_conv - e_poi, 1),
        "add_soc_window_mwh": round(e_after_soc - e_after_conv, 1),
        "add_ageing_mwh": round(e_bol - e_after_soc, 1),
        "e_bol_nameplate_mwh": round(e_bol, 1),
        "overbuild_ratio": round(e_bol / e_poi, 3),
        "s_pcs_mva": round(s_pcs_mva, 1),
        "q_pcs_mvar": round(q_mvar, 1),
        "containers_20ft_5mwh": math.ceil(e_bol / container_mwh),
    }


if __name__ == "__main__":
    for k, v in size_bess().items():
        print(f"  {k}: {v}")
