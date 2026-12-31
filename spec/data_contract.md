# Standardized Cross-Model Data Contract

To enable automated side-by-side comparison across **Gemini**, **Claude**, and **ChatGPT** (`python3 compare/build_comparison.py`), every model places exactly **4 standardized files** inside `models/<model_name>/data/`:

---

## 1. `assumptions.json`
Flat JSON object capturing the decisive assumptions that explain why models agree or diverge:

```json
{
  "model_name": "Gemini",
  "version": "v3.1",
  "last_updated": "2026-12-31",
  "accounting_basis": "Pure GAAP",
  "dollar_basis": "2026 Real USD",
  "asp_2026_kw": 3450,
  "c0_prod_cogs_2026_kw": 2143,
  "stack_share_2026_pct": 28.0,
  "q0_cum_gw_end2026": 3.15,
  "cum_gw_2035": 36.20,
  "lr_low_blended_pct": 8.1,
  "lr_med_blended_pct": 13.3,
  "lr_high_blended_pct": 17.7,
  "bloom_site_bop_dev_kw": 1750,
  "bloom_heat_rate_hhv": 6415,
  "ppa_tenor_yrs": 15,
  "project_wacc_pct": 10.0,
  "capacity_factor_pct": 90.0,
  "gas_base_mmbtu": 4.50,
  "includes_bess": false,
  "includes_sec48e_itc": true,
  "sec48e_net_itc_2026_pct": 25.0,
  "ice_capex_high_kw": 3050,
  "ocgt_capex_high_kw": 3110,
  "ccgt_type": "On-Site 100-250 MW",
  "ccgt_capex_high_kw": 4085,
  "notes": "Short 1-sentence summary of key methodology choices"
}
```

---

## 2. `historical_unit.csv` (Drives Figure 1)
Exact columns:
`period,is_est,mw,asp_kw,bop_kw,stack_kw,install_kw,prod_gm_pct,svc_gm_pct,opex_pct_rev`

- `period`: e.g. `2018`, `2019`, ..., `2025`, `Q3 26`
- `is_est`: `true` or `false` (marks post-2023 derived unit-cost periods as `(est)` on the x-axis)
- `asp_kw`, `bop_kw`, `stack_kw`, `install_kw`: USD per kW (blank if missing—never interpolate)

---

## 3. `wrights_law_2035.csv` (Drives Figure 2)
Exact columns:
`lr_scenario,year,cum_gw,stack_kw,bop_kw,prod_cogs_kw,allin_floor_kw`

- `lr_scenario`: exactly one of `High_LR`, `Med_LR`, `Low_LR`
- `year`: integers `2026` through `2035`

---

## 4. `tco_3x3.csv` (Drives Figures 3 & 4)
Exact columns:
`lr_scenario,comp_regime,competitor,policy,year,gas_mmbtu,bloom_lcoe,bloom_capex_lcoe,bloom_fuel_lcoe,bloom_om_lcoe,comp_lcoe,comp_capex_lcoe,comp_fuel_lcoe,comp_om_lcoe,bloom_capex_kw,comp_capex_kw`

- `lr_scenario`: `High_LR`, `Med_LR`, `Low_LR`
- `comp_regime`: `high` (Stay Same), `med` (Decrease Somewhat), `low` (Historical Baseline)
- `competitor`: `ICE`, `OCGT`, `CCGT`
- `policy`: `unsub` (Unsubsidized) or `itc` (US Section 48E ITC)
- `year`: `2026` through `2035`
- `gas_mmbtu`: `4.5` (base required; optionally also `3.0`, `3.5`, `8.0`)

---

## Copy-Paste Export Prompt for Claude / ChatGPT
Give this prompt to Claude or ChatGPT once their Phase 1 model is ready:

> Export your Phase 1 Bloom Energy model outputs into `models/<your_model>/data/` matching `spec/data_contract.md` exactly: `assumptions.json`, `historical_unit.csv`, `wrights_law_2035.csv`, and `tco_3x3.csv`. Keep `lr_scenario` as `High_LR`/`Med_LR`/`Low_LR`, `comp_regime` as `high`/`med`/`low`, `competitor` as `ICE`/`OCGT`/`CCGT`, and `policy` as `unsub`/`itc`. Do not read or copy files from sibling folders under `models/`.
