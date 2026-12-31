import csv
import json
import math
import os

MODEL_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(MODEL_DIR, "data")
EXT_DIR = os.path.join(DATA_DIR, "extended")
os.makedirs(EXT_DIR, exist_ok=True)

# =============================================================================
# BLOOM ENERGY (NYSE: BE) — PHASE 1 MODEL (GEMINI v3.1: GENERATOR-VS-GENERATOR)
# Outputs:
#   1. Standardized 4-file cross-model contract in models/gemini/data/:
#        - assumptions.json
#        - historical_unit.csv
#        - wrights_law_2035.csv
#        - tco_3x3.csv
#   2. Full extended v3.1 audit tables in models/gemini/data/extended/:
#        - historical_financials.csv
#        - bloom_2035_scenarios.csv
#        - competitor_capex_3x3.csv
#        - competitor_tco_3x3.csv
#        - gas_sensitivity.csv
# =============================================================================

BASE_ASP_2026 = 3450.0

HISTORICAL = [
    {"period":"FY2018","short":"2018","is_est":False,"prod_rev":401313,"inst_rev":68266,"svc_rev":83382,"elec_rev":79687,"prod_cogs":281275,"inst_cogs":95306,"svc_cogs":100689,"elec_cogs":49628,"rd":89135,"sm":62807,"ga":118817,"mw":80.9,"reported_unit_cost_kw":3372,"stack_share":0.33,"source":"Filing: BE FY2018/FY2020 10-K, Restated"},
    {"period":"FY2019","short":"2019","is_est":False,"prod_rev":556589,"inst_rev":61164,"svc_rev":95785,"elec_rev":71639,"prod_cogs":435479,"inst_cogs":76487,"svc_cogs":100238,"elec_cogs":75386,"rd":104168,"sm":73573,"ga":152650,"mw":119.4,"reported_unit_cost_kw":2881,"stack_share":0.32,"source":"Filing: BE FY2020 10-K, Restated"},
    {"period":"FY2020","short":"2020","is_est":False,"prod_rev":518639,"inst_rev":101885,"svc_rev":109611,"elec_rev":64112,"prod_cogs":332724,"inst_cogs":116542,"svc_cogs":132329,"elec_cogs":46859,"rd":83577,"sm":55916,"ga":107085,"mw":132.6,"reported_unit_cost_kw":2368,"stack_share":0.31,"source":"Filing: BE FY2020 10-K"},
    {"period":"FY2021","short":"2021","is_est":False,"prod_rev":663512,"inst_rev":96059,"svc_rev":144184,"elec_rev":68421,"prod_cogs":471654,"inst_cogs":110214,"svc_cogs":148286,"elec_cogs":44441,"rd":103396,"sm":86499,"ga":122188,"mw":187.9,"reported_unit_cost_kw":2351,"stack_share":0.31,"source":"Filing: BE FY2022/FY2023 10-K"},
    {"period":"FY2022","short":"2022","is_est":False,"prod_rev":880664,"inst_rev":92120,"svc_rev":150954,"elec_rev":75387,"prod_cogs":616178,"inst_cogs":104111,"svc_cogs":168491,"elec_cogs":162057,"rd":150606,"sm":90934,"ga":167740,"mw":228.1,"reported_unit_cost_kw":2453,"stack_share":0.30,"source":"Filing: BE FY2023 10-K"},
    {"period":"FY2023","short":"2023","is_est":False,"prod_rev":975245,"inst_rev":92796,"svc_rev":183065,"elec_rev":82364,"prod_cogs":630105,"inst_cogs":105735,"svc_cogs":220927,"elec_cogs":178909,"rd":155865,"sm":89961,"ga":160875,"mw":268.2,"reported_unit_cost_kw":2108,"stack_share":0.30,"source":"Filing: BE FY2023/FY2025 10-K"},
    {"period":"FY2024","short":"2024","is_est":True,"prod_rev":1085153,"inst_rev":122318,"svc_rev":213542,"elec_rev":52843,"prod_cogs":685847,"inst_cogs":129446,"svc_cogs":214961,"elec_cogs":38954,"rd":148629,"sm":68005,"ga":165105,"mw":1085153/3550.0,"reported_unit_cost_kw":None,"stack_share":0.29,"source":"Filing: BE FY2024/FY2025 10-K; MW est @ $3,550/kW"},
    {"period":"FY2025","short":"2025","is_est":True,"prod_rev":1531281,"inst_rev":204068,"svc_rev":228295,"elec_rev":60350,"prod_cogs":1531281-538440,"inst_cogs":204068-(-1878),"svc_cogs":228295-22906,"elec_cogs":60350-27932,"rd":185993,"sm":130228,"ga":198377,"mw":1531281/3500.0,"reported_unit_cost_kw":None,"stack_share":0.285,"source":"Filing: BE FY2025 10-K; MW est @ $3,500/kW"},
    {"period":"9M2026","short":None,"is_est":True,"prod_rev":2662371,"inst_rev":161764,"svc_rev":198459,"elec_rev":29662,"prod_cogs":1690167,"inst_cogs":176863,"svc_cogs":165320,"elec_cogs":21686,"rd":179868,"sm":133893,"ga":204583,"mw":2662371/BASE_ASP_2026,"reported_unit_cost_kw":None,"stack_share":0.28,"source":"Filing: BE Q3 2026 10-Q (GAAP); MW est @ $3,450/kW"},
    {"period":"Q3_2026","short":"Q3 26","is_est":True,"prod_rev":1073610,"inst_rev":84855,"svc_rev":67557,"elec_rev":9815,"prod_cogs":666978,"inst_cogs":88954,"svc_cogs":55508,"elec_cogs":7293,"rd":64146,"sm":52409,"ga":75100,"mw":1073610/BASE_ASP_2026,"reported_unit_cost_kw":None,"stack_share":0.28,"source":"Filing: BE Q3 2026 10-Q (GAAP); MW est @ $3,450/kW"},
]

hist_rows = []
contract_hist_rows = []
cum_mw_gross = 250.0

for h in HISTORICAL:
    tot_rev = h["prod_rev"] + h["inst_rev"] + h["svc_rev"] + h["elec_rev"]
    tot_cogs = h["prod_cogs"] + h["inst_cogs"] + h["svc_cogs"] + h["elec_cogs"]
    gp = tot_rev - tot_cogs
    opex = h["rd"] + h["sm"] + h["ga"]
    op_inc = gp - opex
    asp_kw = h["prod_rev"] / h["mw"]
    gaap_cogs_kw = h["prod_cogs"] / h["mw"]
    stack_kw = gaap_cogs_kw * h["stack_share"]
    bop_kw = gaap_cogs_kw * (1.0 - h["stack_share"])
    inst_kw = h["inst_cogs"] / h["mw"]
    prod_gm = (h["prod_rev"] - h["prod_cogs"]) / h["prod_rev"] * 100.0
    svc_gm = (h["svc_rev"] - h["svc_cogs"]) / h["svc_rev"] * 100.0
    opex_pct = opex / tot_rev * 100.0

    if h["period"].startswith("FY"):
        cum_mw_gross += h["mw"]
        row_cum_mw = cum_mw_gross
    elif h["period"] == "9M2026":
        row_cum_mw = cum_mw_gross + h["mw"]
    else:
        row_cum_mw = cum_mw_gross + (2662371 / BASE_ASP_2026)

    hist_rows.append({
        "Period": h["period"], "Total_Rev_$M": round(tot_rev/1000,1), "Prod_Rev_$M": round(h["prod_rev"]/1000,1),
        "Inst_Rev_$M": round(h["inst_rev"]/1000,1), "Svc_Rev_$M": round(h["svc_rev"]/1000,1), "Elec_Rev_$M": round(h["elec_rev"]/1000,1),
        "Total_GP_$M": round(gp/1000,1), "Total_GM_%": round(gp/tot_rev*100,1),
        "Prod_GM_%": round(prod_gm,1), "Svc_GM_%": round(svc_gm,1),
        "Inst_GM_%": round((h["inst_rev"]-h["inst_cogs"])/h["inst_rev"]*100,1),
        "Elec_GM_%": round((h["elec_rev"]-h["elec_cogs"])/h["elec_rev"]*100,1),
        "RD_$M": round(h["rd"]/1000,1), "SM_$M": round(h["sm"]/1000,1), "GA_$M": round(h["ga"]/1000,1),
        "Total_OpEx_$M": round(opex/1000,1), "OpEx_%_Rev": round(opex_pct,1),
        "OpInc_$M": round(op_inc/1000,1), "OpMargin_%": round(op_inc/tot_rev*100,1),
        "MW_Deployed": round(h["mw"],1), "Cum_GW_Gross": round(row_cum_mw/1000,2),
        "Prod_ASP_$/kW": round(asp_kw,0), "GAAP_Prod_COGS_$/kW": round(gaap_cogs_kw,0),
        "Mgmt_Unit_Cost_$/kW": h["reported_unit_cost_kw"] if h["reported_unit_cost_kw"] is not None else "",
        "Est_Stack_COGS_$/kW": round(stack_kw,0), "Est_BoP_COGS_$/kW": round(bop_kw,0),
        "OpEx_$/kW": round(opex/h["mw"],0), "Source": h["source"],
    })

    if h["short"] is not None:
        contract_hist_rows.append({
            "period": h["short"],
            "is_est": "true" if h["is_est"] else "false",
            "mw": round(h["mw"], 1),
            "asp_kw": int(round(asp_kw)),
            "bop_kw": int(round(bop_kw)),
            "stack_kw": int(round(stack_kw)),
            "install_kw": int(round(inst_kw)),
            "prod_gm_pct": round(prod_gm, 1),
            "svc_gm_pct": round(svc_gm, 1),
            "opex_pct_rev": round(opex_pct, 1),
        })

with open(os.path.join(EXT_DIR, "historical_financials.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(hist_rows[0].keys()))
    w.writeheader(); w.writerows(hist_rows)

with open(os.path.join(DATA_DIR, "historical_unit.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(contract_hist_rows[0].keys()))
    w.writeheader(); w.writerows(contract_hist_rows)

# -----------------------------------------------------------------------------
# 2. WRIGHT'S LAW & UNIFIED P&L (2026E - 2035)
# -----------------------------------------------------------------------------
YEARS = list(range(2026, 2036))
ANNUAL_GW = {2026:1.14,2027:1.80,2028:2.40,2029:3.00,2030:3.50,2031:3.90,2032:4.20,2033:4.50,2034:4.75,2035:5.00}
CUM_GW_GROSS_END25 = cum_mw_gross / 1000.0
ACTIVE_FLEET_END25 = 1.50
CUM_GW = {}
r = CUM_GW_GROSS_END25
for y in YEARS:
    r += ANNUAL_GW[y]; CUM_GW[y] = r

Q0 = CUM_GW[2026]
q3_gaap_prod_gm = (1073610 - 666978) / 1073610
q3_gaap_svc_gm = (67557 - 55508) / 67557
TOTAL_C0 = BASE_ASP_2026 * (1.0 - q3_gaap_prod_gm)  # $2,143.3/kW
STACK_C0 = TOTAL_C0 * 0.28                          # $600.1/kW
BOP_C0 = TOTAL_C0 * 0.72                            # $1,543.2/kW

BLOOM_EPC_KW = 1350.0
BLOOM_DEV_KW = 400.0
BLOOM_N1 = 0.05

LR_SCENARIOS = {
    "High_LR": {"legacy":"High_LR","stack_lr":0.26,"bop_lr":0.15,"stack_life_2026":5,"stack_life_2030":6,"stack_life_2035":7},
    "Med_LR":  {"legacy":"Avg_LR", "stack_lr":0.20,"bop_lr":0.11,"stack_life_2026":5,"stack_life_2030":6,"stack_life_2035":6},
    "Low_LR":  {"legacy":"Low_LR", "stack_lr":0.14,"bop_lr":0.06,"stack_life_2026":5,"stack_life_2030":5,"stack_life_2035":5},
}

def wright_cost(c0, q, q0, lr): return c0 * ((q / q0) ** (math.log(1.0 - lr) / math.log(2.0)))
def crf(r, n): return (r * (1 + r) ** n) / ((1 + r) ** n - 1)
def pvifa(r, n): return (1 - (1 + r) ** (-n)) / r

CF = 0.90
HOURS_YR = 8760.0 * CF  # 7,884 hrs/yr
MWH_KW_YR = HOURS_YR / 1000.0
TENOR_YRS = 15
WACC = 0.10
CRF_15 = crf(WACC, TENOR_YRS)
PVIFA_15 = pvifa(WACC, TENOR_YRS)
GAS_BASE = 4.50

BLOOM_HR_HHV = 6415.0
BLOOM_NONSTACK_FOM = 45.0
BLOOM_SWAP_LABOR = 60.0
BLOOM_SVC_GM_CAP = 0.28

def sec48e_net_itc(year):
    if year <= 2033: return 0.25
    elif year == 2034: return 0.1875
    elif year == 2035: return 0.125
    return 0.0

def bloom_stack_cost_future(sc, year):
    cfg = LR_SCENARIOS[sc]
    q = CUM_GW[year] if year <= 2035 else CUM_GW[2035] + 5.0 * (year - 2035)
    return wright_cost(STACK_C0, q, Q0, cfg["stack_lr"])

def bloom_cohort_service_ann(sc, comm_year):
    cfg = LR_SCENARIOS[sc]
    stack_life = cfg["stack_life_2026"] if comm_year < 2030 else (cfg["stack_life_2030"] if comm_year < 2035 else cfg["stack_life_2035"])
    pv_swaps = 0.0
    t = stack_life
    while t < TENOR_YRS:
        sc_f = bloom_stack_cost_future(sc, comm_year + t)
        sp = (sc_f + BLOOM_SWAP_LABOR) / (1.0 - BLOOM_SVC_GM_CAP)
        pv_swaps += sp / ((1.0 + WACC) ** t)
        if t + stack_life > TENOR_YRS:
            rem = (t + stack_life - TENOR_YRS) / float(stack_life)
            pv_swaps -= (sp * rem) / ((1.0 + WACC) ** TENOR_YRS)
        t += stack_life
    return BLOOM_NONSTACK_FOM + pv_swaps * CRF_15, stack_life

bloom_proj = {sc: {} for sc in LR_SCENARIOS}
proj_rows = []
contract_wright_rows = []

for sc, cfg in LR_SCENARIOS.items():
    new_cohorts = []
    for y in YEARS:
        q = CUM_GW[y]; ann_gw = ANNUAL_GW[y]
        stack_c = wright_cost(STACK_C0, q, Q0, cfg["stack_lr"])
        bop_c = wright_cost(BOP_C0, q, Q0, cfg["bop_lr"])
        tot_c = stack_c + bop_c
        cohort_svc_fee, stack_life = bloom_cohort_service_ann(sc, y)

        asp_comp = BASE_ASP_2026 if y == 2026 else (tot_c / 0.65)
        asp_5050 = BASE_ASP_2026 - 0.50 * (TOTAL_C0 - tot_c)
        prod_gm_5050 = (asp_5050 - tot_c) / asp_5050
        prod_gm_const = (BASE_ASP_2026 - tot_c) / BASE_ASP_2026

        gen_inst_comp = (asp_comp + BLOOM_EPC_KW) * (1.0 + BLOOM_N1) + BLOOM_DEV_KW
        gen_inst_floor = (tot_c + BLOOM_EPC_KW) * (1.0 + BLOOM_N1) + BLOOM_DEV_KW

        legacy_svc_rev_m = ACTIVE_FLEET_END25 * 125.0
        legacy_svc_gm = min(BLOOM_SVC_GM_CAP, 1.0 - (1.0 - q3_gaap_svc_gm) * (0.55 * (stack_c / STACK_C0) + 0.45))
        new_svc_rev_m = sum(gw * fee for gw, fee in new_cohorts) + 0.5 * ann_gw * cohort_svc_fee
        new_svc_gm = min(BLOOM_SVC_GM_CAP, q3_gaap_svc_gm + (BLOOM_SVC_GM_CAP - q3_gaap_svc_gm) * min(1.0, (y - 2026) / 2.0))
        new_cohorts.append((ann_gw, cohort_svc_fee))
        tot_svc_rev_m = legacy_svc_rev_m + new_svc_rev_m
        tot_svc_gp_m = legacy_svc_rev_m * legacy_svc_gm + new_svc_rev_m * new_svc_gm
        blended_svc_gm = tot_svc_gp_m / tot_svc_rev_m

        def build_pnl(prod_asp_kw, prod_gm_val):
            prod_rev_m = ann_gw * prod_asp_kw
            tot_rev_m = prod_rev_m * 1.062 + tot_svc_rev_m + 40.0
            tot_gp_m = prod_rev_m * prod_gm_val + tot_svc_gp_m + 14.0
            opex_m = 505.0 * (1.05 ** (y - 2026)) + 0.06 * tot_rev_m
            op_inc_m = tot_gp_m - opex_m
            return {"rev_m":tot_rev_m,"gm":tot_gp_m/tot_rev_m,"opex_pct":opex_m/tot_rev_m,"op_inc_m":op_inc_m,"om":op_inc_m/tot_rev_m}

        pnl_35gm = build_pnl(BASE_ASP_2026, q3_gaap_prod_gm) if y == 2026 else build_pnl(asp_comp, 0.35)
        pnl_5050 = build_pnl(asp_5050, prod_gm_5050)
        pnl_const = build_pnl(BASE_ASP_2026, prod_gm_const)

        bloom_proj[sc][y] = {
            "stack_c":stack_c,"bop_c":bop_c,"tot_c":tot_c,"asp_comp":asp_comp,
            "gen_inst_comp":gen_inst_comp,"gen_inst_floor":gen_inst_floor,
            "cohort_svc_fee":cohort_svc_fee,"stack_life":stack_life,"blended_svc_gm":blended_svc_gm,
            "pnl_35gm":pnl_35gm,"pnl_5050":pnl_5050,"pnl_const":pnl_const,
        }

        contract_wright_rows.append({
            "lr_scenario": sc,
            "year": y,
            "cum_gw": round(q, 2),
            "stack_kw": round(stack_c, 1),
            "bop_kw": round(bop_c, 1),
            "prod_cogs_kw": round(tot_c, 1),
            "allin_floor_kw": round(gen_inst_floor, 1),
        })

        proj_rows.append({
            "Scenario":cfg["legacy"],"Year":y,"Annual_GW":ann_gw,"Cum_GW_Gross":round(q,2),
            "Stack_COGS_$/kW":round(stack_c,0),"BoP_COGS_$/kW":round(bop_c,0),"Total_Prod_COGS_$/kW":round(tot_c,0),
            "Gen_Floor_$/kW":round(gen_inst_floor,0),"ASP_Comp_$/kW":round(asp_comp,0),"Gen_Inst_Price_$/kW":round(gen_inst_comp,0),
            "ASP_5050_$/kW":round(asp_5050,0),"Prod_GM_5050_%":round(prod_gm_5050*100,1),
            "Const_ASP_Prod_GM_%":round(prod_gm_const*100,1),"Unified_Svc_GM_%":round(blended_svc_gm*100,1),
            "Cohort_Svc_Fee_$/kW_yr":round(cohort_svc_fee,1),
            "Rev_35GM_$M":round(pnl_35gm["rev_m"],0),"Blended_GM_35GM_%":round(pnl_35gm["gm"]*100,1),
            "OpEx_35GM_%_Rev":round(pnl_35gm["opex_pct"]*100,1),"OpInc_35GM_$M":round(pnl_35gm["op_inc_m"],0),
            "OpMargin_35GM_%":round(pnl_35gm["om"]*100,1),"Rev_5050_$M":round(pnl_5050["rev_m"],0),
            "OpInc_5050_$M":round(pnl_5050["op_inc_m"],0),"OpMargin_5050_%":round(pnl_5050["om"]*100,1),
            "Rev_ConstASP_$M":round(pnl_const["rev_m"],0),"OpInc_ConstASP_$M":round(pnl_const["op_inc_m"],0),
            "OpMargin_ConstASP_%":round(pnl_const["om"]*100,1),
        })

with open(os.path.join(EXT_DIR, "bloom_2035_scenarios.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(proj_rows[0].keys()))
    w.writeheader(); w.writerows(proj_rows)

with open(os.path.join(DATA_DIR, "wrights_law_2035.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(contract_wright_rows[0].keys()))
    w.writeheader(); w.writerows(contract_wright_rows)

# -----------------------------------------------------------------------------
# 3. PURE GENERATOR-VS-GENERATOR COMPETITORS (NO BESS, 15-YR / 10% WACC)
# -----------------------------------------------------------------------------
COMPETITORS = {
    "ICE": {
        "legacy": "RICE", "name": "On-Site Reciprocating Engine (ICE)",
        "base_low": 2145.0, "base_high": 2500.0,
        "n1": 0.10, "dev_kw": 300.0,
        "heat_rate_hhv": 8100.0, "fom_kw_yr": 44.65, "vom_mwh": 7.23,
    },
    "OCGT": {
        "legacy": "Aero_GT", "name": "On-Site OCGT / Aeroderivative Turbine",
        "base_low": 1767.0, "base_high": 2400.0,
        "n1": 0.15, "dev_kw": 350.0,
        "heat_rate_hhv": 9447.0, "fom_kw_yr": 30.00, "vom_mwh": 14.00,
    },
    "CCGT": {
        "legacy": "OnSite_CCGT", "name": "On-Site Data Center CCGT (100-250 MW)",
        "base_low": 2350.0, "base_high": 3350.0,
        "n1": 0.10, "dev_kw": 400.0,
        "heat_rate_hhv": 7000.0, "fom_kw_yr": 25.00, "vom_mwh": 4.50,
    },
}

for k, v in COMPETITORS.items():
    v["base_med"] = 0.5 * (v["base_low"] + v["base_high"])
    for reg in ("low", "med", "high"):
        v[f"capex_{reg}"] = v[f"base_{reg}"] * (1.0 + v["n1"]) + v["dev_kw"]

def comp_gen_tco(comp_key, regime, gas_price=GAS_BASE):
    c = COMPETITORS[comp_key]
    capex = c[f"capex_{regime}"]
    ann_capex = capex * CRF_15
    ann_fuel = (c["heat_rate_hhv"] / 1e6) * gas_price * HOURS_YR
    ann_om = c["fom_kw_yr"] * (1.0 + c["n1"]) + c["vom_mwh"] * MWH_KW_YR
    tot_ann = ann_capex + ann_fuel + ann_om
    return {
        "capex": capex, "lcoe_capex": ann_capex/MWH_KW_YR,
        "lcoe_fuel": ann_fuel/MWH_KW_YR, "lcoe_om": ann_om/MWH_KW_YR,
        "lcoe": tot_ann/MWH_KW_YR, "npv15_kw": tot_ann * PVIFA_15,
    }

def bloom_gen_tco(sc, comm_year, gas_price=GAS_BASE, apply_itc=False):
    cfg = LR_SCENARIOS[sc]
    q = CUM_GW[comm_year]
    stack_c = wright_cost(STACK_C0, q, Q0, cfg["stack_lr"])
    bop_c = wright_cost(BOP_C0, q, Q0, cfg["bop_lr"])
    tot_c = stack_c + bop_c
    equip = BASE_ASP_2026 if comm_year == 2026 else (tot_c / 0.65)

    capex_gross = (equip + BLOOM_EPC_KW) * (1.0 + BLOOM_N1) + BLOOM_DEV_KW
    itc = sec48e_net_itc(comm_year) if apply_itc else 0.0
    capex_net = capex_gross * (1.0 - itc)

    ann_capex = capex_net * CRF_15
    ann_fuel = (BLOOM_HR_HHV / 1e6) * gas_price * HOURS_YR
    svc_ann, stack_life = bloom_cohort_service_ann(sc, comm_year)
    ann_om = svc_ann + 0.05 * BLOOM_NONSTACK_FOM
    tot_ann = ann_capex + ann_fuel + ann_om
    return {
        "capex_gross": capex_gross, "capex_net": capex_net, "itc": itc, "stack_life": stack_life,
        "lcoe_capex": ann_capex/MWH_KW_YR, "lcoe_fuel": ann_fuel/MWH_KW_YR, "lcoe_om": ann_om/MWH_KW_YR,
        "lcoe": tot_ann/MWH_KW_YR, "npv15_kw": tot_ann * PVIFA_15,
    }

# Standardized tco_3x3.csv across all 4 gas sensitivities (3.0, 3.5, 4.5, 8.0)
contract_tco_rows = []
for sc in ("High_LR", "Med_LR", "Low_LR"):
    for reg in ("high", "med", "low"):
        for comp in ("ICE", "OCGT", "CCGT"):
            for policy, use_itc in (("unsub", False), ("itc", True)):
                for gas in (3.0, 3.5, 4.5, 8.0):
                    ct = comp_gen_tco(comp, reg, gas)
                    for y in YEARS:
                        bt = bloom_gen_tco(sc, y, gas, use_itc)
                        contract_tco_rows.append({
                            "lr_scenario": sc,
                            "comp_regime": reg,
                            "competitor": comp,
                            "policy": policy,
                            "year": y,
                            "gas_mmbtu": gas,
                            "bloom_lcoe": round(bt["lcoe"], 2),
                            "bloom_capex_lcoe": round(bt["lcoe_capex"], 2),
                            "bloom_fuel_lcoe": round(bt["lcoe_fuel"], 2),
                            "bloom_om_lcoe": round(bt["lcoe_om"], 2),
                            "comp_lcoe": round(ct["lcoe"], 2),
                            "comp_capex_lcoe": round(ct["lcoe_capex"], 2),
                            "comp_fuel_lcoe": round(ct["lcoe_fuel"], 2),
                            "comp_om_lcoe": round(ct["lcoe_om"], 2),
                            "bloom_capex_kw": round(bt["capex_net"], 1),
                            "comp_capex_kw": round(ct["capex"], 1),
                        })

with open(os.path.join(DATA_DIR, "tco_3x3.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(contract_tco_rows[0].keys()))
    w.writeheader(); w.writerows(contract_tco_rows)

# Standardized assumptions.json
assumptions = {
    "model_name": "Gemini",
    "version": "v3.1",
    "last_updated": "2026-12-31",
    "accounting_basis": "Pure GAAP",
    "dollar_basis": "2026 Real USD",
    "asp_2026_kw": int(round(BASE_ASP_2026)),
    "c0_prod_cogs_2026_kw": int(round(TOTAL_C0)),
    "stack_share_2026_pct": 28.0,
    "q0_cum_gw_end2026": round(Q0, 2),
    "cum_gw_2035": round(CUM_GW[2035], 2),
    "lr_low_blended_pct": 8.1,
    "lr_med_blended_pct": 13.3,
    "lr_high_blended_pct": 17.7,
    "bloom_site_bop_dev_kw": int(round(BLOOM_EPC_KW + BLOOM_DEV_KW)),
    "bloom_heat_rate_hhv": int(round(BLOOM_HR_HHV)),
    "ppa_tenor_yrs": TENOR_YRS,
    "project_wacc_pct": round(WACC * 100.0, 1),
    "capacity_factor_pct": round(CF * 100.0, 1),
    "gas_base_mmbtu": GAS_BASE,
    "includes_bess": False,
    "includes_sec48e_itc": True,
    "sec48e_net_itc_2026_pct": 25.0,
    "ice_capex_high_kw": int(round(COMPETITORS["ICE"]["capex_high"])),
    "ocgt_capex_high_kw": int(round(COMPETITORS["OCGT"]["capex_high"])),
    "ccgt_type": "On-Site 100-250 MW",
    "ccgt_capex_high_kw": int(round(COMPETITORS["CCGT"]["capex_high"])),
    "notes": "Pure GAAP Q3 2026 baseline ($3,450/kW ASP, 37.9% Prod GM); generator-only vs BNEF (no BESS); split Stack/BoP Wright's Law; unified 28% GM service cap; OBBBA §48E ITC on Bloom only."
}

with open(os.path.join(DATA_DIR, "assumptions.json"), "w") as f:
    json.dump(assumptions, f, indent=2)
    f.write("\n")

# Extended summary CSVs (matching v3.1 report tables)
capex_rows = []
for k in ("ICE", "OCGT", "CCGT"):
    for reg in ("low", "med", "high"):
        cc = COMPETITORS[k][f"capex_{reg}"]
        for sc in ("Low_LR", "Med_LR", "High_LR"):
            xu, xi, xf = "None (>2035)", "None (>2035)", "None (>2035)"
            for y in YEARS:
                p = bloom_proj[sc][y]["gen_inst_comp"]
                fc = bloom_proj[sc][y]["gen_inst_floor"]
                pi = p * (1.0 - sec48e_net_itc(y))
                if xu == "None (>2035)" and p <= cc: xu = str(y)
                if xi == "None (>2035)" and pi <= cc: xi = str(y)
                if xf == "None (>2035)" and fc <= cc: xf = str(y)
            capex_rows.append({
                "Competitor":COMPETITORS[k]["legacy"],"Comp_Regime":reg,"Comp_Gen_CapEx_$/kW":round(cc,0),
                "Bloom_LR":LR_SCENARIOS[sc]["legacy"],
                "Bloom_2026":round(bloom_proj[sc][2026]["gen_inst_comp"],0),
                "Bloom_2030":round(bloom_proj[sc][2030]["gen_inst_comp"],0),
                "Bloom_2035":round(bloom_proj[sc][2035]["gen_inst_comp"],0),
                "Spread_Unsub_2035":round(bloom_proj[sc][2035]["gen_inst_comp"]-cc,0),
                "Parity_Yr_Unsub":xu,"Parity_Yr_US_48E":xi,"Parity_Yr_Floor":xf,
            })

with open(os.path.join(EXT_DIR, "competitor_capex_3x3.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(capex_rows[0].keys()))
    w.writeheader(); w.writerows(capex_rows)

tco_rows = []
for k in ("ICE", "OCGT", "CCGT"):
    for reg in ("low", "med", "high"):
        ct = comp_gen_tco(k, reg, GAS_BASE)
        for sc in ("Low_LR", "Med_LR", "High_LR"):
            xu, xi = "None (>2035)", "None (>2035)"
            for y in YEARS:
                if xu == "None (>2035)" and bloom_gen_tco(sc, y, GAS_BASE, False)["lcoe"] <= ct["lcoe"]: xu = str(y)
                if xi == "None (>2035)" and bloom_gen_tco(sc, y, GAS_BASE, True)["lcoe"] <= ct["lcoe"]: xi = str(y)
            b26, b30, b35 = [bloom_gen_tco(sc, y, GAS_BASE, False) for y in (2026, 2030, 2035)]
            i26, i33, i35 = [bloom_gen_tco(sc, y, GAS_BASE, True) for y in (2026, 2033, 2035)]
            tco_rows.append({
                "Competitor":COMPETITORS[k]["legacy"],"Comp_Regime":reg,"Comp_LCOE_$/MWh":round(ct["lcoe"],1),
                "Comp_NPV15_$/kW":round(ct["npv15_kw"],0),"Bloom_LR":LR_SCENARIOS[sc]["legacy"],
                "Unsub_2026":round(b26["lcoe"],1),"Unsub_2030":round(b30["lcoe"],1),"Unsub_2035":round(b35["lcoe"],1),
                "Unsub_Spread_2035":round(b35["lcoe"]-ct["lcoe"],1),"Parity_Yr_Unsub":xu,
                "ITC_2026":round(i26["lcoe"],1),"ITC_2033":round(i33["lcoe"],1),"ITC_2035":round(i35["lcoe"],1),"Parity_Yr_US_48E":xi,
            })

with open(os.path.join(EXT_DIR, "competitor_tco_3x3.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(tco_rows[0].keys()))
    w.writeheader(); w.writerows(tco_rows)

gas_rows = []
for gp in (3.0, 3.5, 4.5, 5.0, 8.0):
    b26, b30, b35 = [bloom_gen_tco("Med_LR", y, gp, False)["lcoe"] for y in (2026, 2030, 2035)]
    i26, i30 = [bloom_gen_tco("Med_LR", y, gp, True)["lcoe"] for y in (2026, 2030)]
    rice, aero, ccgt = [comp_gen_tco(k, "med", gp)["lcoe"] for k in ("ICE", "OCGT", "CCGT")]
    gas_rows.append({
        "Gas_$/MMBtu":gp,"Bloom_Unsub_26":round(b26,1),"Bloom_Unsub_30":round(b30,1),"Bloom_Unsub_35":round(b35,1),
        "Bloom_48E_26":round(i26,1),"Bloom_48E_30":round(i30,1),
        "ICE_Med":round(rice,1),"OCGT_Med":round(aero,1),"OnSite_CCGT_Med":round(ccgt,1),
        "Unsub35_vs_ICE":round(b35-rice,1),"Unsub35_vs_OCGT":round(b35-aero,1),"Unsub35_vs_CCGT":round(b35-ccgt,1),
    })

with open(os.path.join(EXT_DIR, "gas_sensitivity.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(gas_rows[0].keys()))
    w.writeheader(); w.writerows(gas_rows)

print(f"Generated 4 standardized contract files in {DATA_DIR} ({len(contract_tco_rows)} TCO rows) + 5 extended audit CSVs in {EXT_DIR}.")
