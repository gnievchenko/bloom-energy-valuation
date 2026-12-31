#!/usr/bin/env python3
"""
Build the automated cross-model comparison layer for Bloom Energy (NYSE: BE).

Scans models/{gemini,claude,chatgpt}/data/ for the 4 standardized contract files
defined in spec/data_contract.md:
  - assumptions.json
  - historical_unit.csv
  - wrights_law_2035.csv
  - tco_3x3.csv

Outputs:
  - compare/comparison_data.js  (consumed by compare/index.html over file:// or GitHub Pages)
  - compare/assumptions_diff.md (human-readable Markdown table for GitHub PR reviews)
"""

import csv
import datetime
import json
import os
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS_DIR = os.path.join(ROOT_DIR, "models")
COMPARE_DIR = os.path.join(ROOT_DIR, "compare")

MODEL_SPECS = [
    {"id": "gemini",  "label": "Gemini",  "color": "#2A78D6"},
    {"id": "claude",  "label": "Claude",  "color": "#E34948"},
    {"id": "chatgpt", "label": "ChatGPT", "color": "#1BAF7A"},
]

REQUIRED_HIST_COLS = [
    "period", "is_est", "mw", "asp_kw", "bop_kw", "stack_kw",
    "install_kw", "prod_gm_pct", "svc_gm_pct", "opex_pct_rev",
]
REQUIRED_WRIGHT_COLS = [
    "lr_scenario", "year", "cum_gw", "stack_kw", "bop_kw",
    "prod_cogs_kw", "allin_floor_kw",
]
REQUIRED_TCO_COLS = [
    "lr_scenario", "comp_regime", "competitor", "policy", "year", "gas_mmbtu",
    "bloom_lcoe", "bloom_capex_lcoe", "bloom_fuel_lcoe", "bloom_om_lcoe",
    "comp_lcoe", "comp_capex_lcoe", "comp_fuel_lcoe", "comp_om_lcoe",
    "bloom_capex_kw", "comp_capex_kw",
]

ASSUMPTION_FIELDS = [
    ("version",                 "Model Version",                     ""),
    ("last_updated",            "Last Updated",                      ""),
    ("accounting_basis",        "Accounting Basis",                  ""),
    ("dollar_basis",            "Dollar Basis",                      ""),
    ("asp_2026_kw",             "2026 Product ASP",                  "$/kW"),
    ("c0_prod_cogs_2026_kw",    "2026 Product COGS (C0)",            "$/kW"),
    ("stack_share_2026_pct",    "2026 Stack Share of Prod COGS",     "%"),
    ("q0_cum_gw_end2026",       "End-2026 Cumulative GW (Q0)",       "GW"),
    ("cum_gw_2035",             "2035 Cumulative GW",                "GW"),
    ("lr_high_blended_pct",     "High Learning Rate (Blended)",      "%"),
    ("lr_med_blended_pct",      "Medium Learning Rate (Blended)",    "%"),
    ("lr_low_blended_pct",      "Low Learning Rate (Blended)",       "%"),
    ("bloom_site_bop_dev_kw",   "Bloom Site BoP + Dev CapEx",        "$/kW"),
    ("bloom_heat_rate_hhv",     "Bloom Heat Rate (HHV)",             "Btu/kWh"),
    ("ppa_tenor_yrs",           "PPA / Amortization Tenor",          "yrs"),
    ("project_wacc_pct",        "Project WACC",                      "%"),
    ("capacity_factor_pct",     "Capacity Factor",                   "%"),
    ("gas_base_mmbtu",          "Base Gas Price (HHV)",              "$/MMBtu"),
    ("includes_bess",           "Includes BESS?",                    ""),
    ("includes_sec48e_itc",     "Models US Section 48E ITC?",        ""),
    ("sec48e_net_itc_2026_pct", "2026 Net Effective §48E ITC",       "%"),
    ("ice_capex_high_kw",       "ICE CapEx (High / Stay Same)",      "$/kW"),
    ("ocgt_capex_high_kw",      "OCGT CapEx (High / Stay Same)",     "$/kW"),
    ("ccgt_type",               "CCGT Benchmark Class",              ""),
    ("ccgt_capex_high_kw",      "CCGT CapEx (High / Stay Same)",     "$/kW"),
]


def parse_float(val):
    if val is None or str(val).strip() == "":
        return None
    return float(val)


def parse_bool(val):
    return str(val).strip().lower() in ("true", "1", "yes")


def read_csv_checked(path, required_cols):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError(f"{path}: empty CSV")
        missing = [c for c in required_cols if c not in reader.fieldnames]
        if missing:
            raise ValueError(f"{path}: missing required columns {missing}")
        return list(reader)


def load_model(spec):
    mid = spec["id"]
    mdir = os.path.join(MODELS_DIR, mid)
    ddir = os.path.join(mdir, "data")
    files = {
        "assumptions": os.path.join(ddir, "assumptions.json"),
        "historical":  os.path.join(ddir, "historical_unit.csv"),
        "wrights":     os.path.join(ddir, "wrights_law_2035.csv"),
        "tco":         os.path.join(ddir, "tco_3x3.csv"),
    }
    present = {k: os.path.exists(v) for k, v in files.items()}
    has_charts = os.path.exists(os.path.join(mdir, "charts", "index.html"))
    has_report = os.path.exists(os.path.join(mdir, "report.md"))

    if not any(present.values()):
        return {
            "id": mid,
            "label": spec["label"],
            "color": spec["color"],
            "status": "pending",
            "has_charts": has_charts,
            "has_report": has_report,
            "files_present": present,
            "errors": [],
        }

    missing_files = [k for k, ok in present.items() if not ok]
    if missing_files:
        return {
            "id": mid,
            "label": spec["label"],
            "color": spec["color"],
            "status": "incomplete",
            "has_charts": has_charts,
            "has_report": has_report,
            "files_present": present,
            "errors": [f"Missing contract files: {', '.join(missing_files)}"],
        }

    errors = []
    try:
        with open(files["assumptions"], encoding="utf-8") as f:
            assumptions = json.load(f)

        hist_raw = read_csv_checked(files["historical"], REQUIRED_HIST_COLS)
        hist = []
        for r in hist_raw:
            hist.append({
                "period": r["period"].strip(),
                "is_est": parse_bool(r["is_est"]),
                "mw": parse_float(r["mw"]),
                "asp_kw": parse_float(r["asp_kw"]),
                "bop_kw": parse_float(r["bop_kw"]),
                "stack_kw": parse_float(r["stack_kw"]),
                "install_kw": parse_float(r["install_kw"]),
                "prod_gm_pct": parse_float(r["prod_gm_pct"]),
                "svc_gm_pct": parse_float(r["svc_gm_pct"]),
                "opex_pct_rev": parse_float(r["opex_pct_rev"]),
            })

        wright_raw = read_csv_checked(files["wrights"], REQUIRED_WRIGHT_COLS)
        wright = []
        for r in wright_raw:
            sc = r["lr_scenario"].strip()
            if sc == "Avg_LR":
                sc = "Med_LR"
            wright.append({
                "lr_scenario": sc,
                "year": int(r["year"]),
                "cum_gw": parse_float(r["cum_gw"]),
                "stack_kw": parse_float(r["stack_kw"]),
                "bop_kw": parse_float(r["bop_kw"]),
                "prod_cogs_kw": parse_float(r["prod_cogs_kw"]),
                "allin_floor_kw": parse_float(r["allin_floor_kw"]),
            })

        tco_raw = read_csv_checked(files["tco"], REQUIRED_TCO_COLS)
        tco = []
        gas_prices = set()
        for r in tco_raw:
            sc = r["lr_scenario"].strip()
            if sc == "Avg_LR":
                sc = "Med_LR"
            gp = parse_float(r["gas_mmbtu"])
            if gp is not None:
                gas_prices.add(gp)
            tco.append({
                "lr_scenario": sc,
                "comp_regime": r["comp_regime"].strip().lower(),
                "competitor": r["competitor"].strip().upper(),
                "policy": r["policy"].strip().lower(),
                "year": int(r["year"]),
                "gas_mmbtu": gp,
                "bloom_lcoe": parse_float(r["bloom_lcoe"]),
                "bloom_capex_lcoe": parse_float(r["bloom_capex_lcoe"]),
                "bloom_fuel_lcoe": parse_float(r["bloom_fuel_lcoe"]),
                "bloom_om_lcoe": parse_float(r["bloom_om_lcoe"]),
                "comp_lcoe": parse_float(r["comp_lcoe"]),
                "comp_capex_lcoe": parse_float(r["comp_capex_lcoe"]),
                "comp_fuel_lcoe": parse_float(r["comp_fuel_lcoe"]),
                "comp_om_lcoe": parse_float(r["comp_om_lcoe"]),
                "bloom_capex_kw": parse_float(r["bloom_capex_kw"]),
                "comp_capex_kw": parse_float(r["comp_capex_kw"]),
            })

        return {
            "id": mid,
            "label": spec["label"],
            "color": spec["color"],
            "status": "ready",
            "has_charts": has_charts,
            "has_report": has_report,
            "files_present": present,
            "errors": errors,
            "gas_prices": sorted(gas_prices),
            "assumptions": assumptions,
            "historical": hist,
            "wrights_law": wright,
            "tco_3x3": tco,
        }
    except Exception as exc:
        return {
            "id": mid,
            "label": spec["label"],
            "color": spec["color"],
            "status": "error",
            "has_charts": has_charts,
            "has_report": has_report,
            "files_present": present,
            "errors": [str(exc)],
        }


def fmt_assumption(val, unit):
    if val is None:
        return "—"
    if isinstance(val, bool):
        return "Yes" if val else "No"
    if isinstance(val, (int, float)):
        if unit == "$/kW":
            return f"${val:,.0f}/kW"
        if unit == "$/MMBtu":
            return f"${val:.2f}/MMBtu"
        if unit == "%":
            return f"{val:.1f}%"
        if unit == "GW":
            return f"{val:.2f} GW"
        if unit == "Btu/kWh":
            return f"{val:,.0f} Btu/kWh"
        if unit == "yrs":
            return f"{int(val)} yrs"
        return str(val)
    return str(val)


def write_assumptions_diff_md(models):
    lines = [
        "# Cross-Model Assumptions Diff — Bloom Energy (`NYSE: BE`)",
        "",
        f"_Auto-generated by `compare/build_comparison.py` on {datetime.date.today().isoformat()}._",
        "",
        "| Assumption | Gemini | Claude | ChatGPT | Spread / Notes |",
        "| :--- | :---: | :---: | :---: | :--- |",
    ]
    by_id = {m["id"]: m for m in models}
    for key, label, unit in ASSUMPTION_FIELDS:
        vals = []
        raw_nums = []
        for mid in ("gemini", "claude", "chatgpt"):
            m = by_id[mid]
            if m["status"] == "ready" and key in m["assumptions"]:
                v = m["assumptions"][key]
                vals.append(fmt_assumption(v, unit))
                if isinstance(v, (int, float)) and not isinstance(v, bool):
                    raw_nums.append(float(v))
            else:
                vals.append("_Pending_")
        if len(raw_nums) >= 2:
            lo, hi = min(raw_nums), max(raw_nums)
            spread = "Aligned" if abs(hi - lo) < 1e-9 else f"Range: {fmt_assumption(lo, unit)} – {fmt_assumption(hi, unit)}"
        else:
            spread = "Awaiting >=2 models"
        lines.append(f"| **{label}** | {vals[0]} | {vals[1]} | {vals[2]} | {spread} |")

    lines.append("")
    lines.append("## Methodology Notes")
    lines.append("")
    for mid in ("gemini", "claude", "chatgpt"):
        m = by_id[mid]
        if m["status"] == "ready":
            note = m["assumptions"].get("notes", "No notes provided.")
            lines.append(f"- **{m['label']} ({m['assumptions'].get('version', 'n/a')})**: {note}")
        else:
            lines.append(f"- **{m['label']}**: _{m['status'].capitalize()}_ — drop 4 contract files into `models/{mid}/data/` and re-run `python3 compare/build_comparison.py`.")

    out_path = os.path.join(COMPARE_DIR, "assumptions_diff.md")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return out_path


def main():
    os.makedirs(COMPARE_DIR, exist_ok=True)
    models = [load_model(spec) for spec in MODEL_SPECS]

    has_error = False
    for m in models:
        print(f"  [{m['status'].upper():10s}] {m['label']:8s} (charts={m['has_charts']}, report={m['has_report']})")
        if m["errors"]:
            has_error = True
            for err in m["errors"]:
                print(f"               ERROR: {err}", file=sys.stderr)

    payload = {
        "generated_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "assumption_fields": [
            {"key": k, "label": lbl, "unit": u} for k, lbl, u in ASSUMPTION_FIELDS
        ],
        "models": models,
    }

    js_path = os.path.join(COMPARE_DIR, "comparison_data.js")
    with open(js_path, "w", encoding="utf-8") as f:
        f.write("// Auto-generated by compare/build_comparison.py — do not hand-edit.\n")
        f.write("window.COMPARISON_DATA = ")
        json.dump(payload, f, separators=(",", ":"))
        f.write(";\n")

    md_path = write_assumptions_diff_md(models)
    ready_cnt = sum(1 for m in models if m["status"] == "ready")
    print(f"\nWrote {js_path} and {md_path} ({ready_cnt}/3 models ready).")
    if has_error:
        sys.exit(1)


if __name__ == "__main__":
    main()
