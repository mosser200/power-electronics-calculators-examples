# Power Electronics & HV Battery Calculators — Python Verification Examples

Open-source Python scripts (MIT License) accompanying the free browser-based engineering calculators and design guides at **[yasser-engineering.com/tools/](https://yasser-engineering.com/tools/)**.

## Included Scripts

1. **`hv_precharge_rk4.py`** — 4th-order Runge-Kutta (RK4) solver for the nonlinear high-voltage DC-link precharge differential equation with bleeder resistance, constant-power auxiliary DC-DC wake-up stall, and adiabatic single-pulse / short-circuit timeout resistor energy.
   - Interactive browser calculator: [HV Precharge Circuit Calculator](https://yasser-engineering.com/tools/precharge-calculator/)

2. **`lcl_filter_weak_grid.py`** — Computes stiff-grid and weak-grid LCL filter resonance frequency shift across Short-Circuit Ratios (SCR 100 down to SCR 10) relative to the digital control stability boundary `f_s / 6` (worked 100 kW, 400 V, 50 Hz benchmark).
   - Step-by-step design guide: [LCL Filter Design Guide](https://yasser-engineering.com/lcl-filter-design/)
   - Interactive browser calculator: [LCL Filter Designer](https://yasser-engineering.com/tools/lcl-filter-designer/)

## Quick Start

Requires Python 3.8+ (standard library only, no external dependencies):

```bash
python hv_precharge_rk4.py
python lcl_filter_weak_grid.py
```

## Author

Mohamed Yasser El Mekadem — [ORCID 0009-0009-9745-8483](https://orcid.org/0009-0009-9745-8483) | [yasser-engineering.com](https://yasser-engineering.com/)
