# Bloom Energy (`NYSE: BE`) — Phase 1 Valuation Audit Log

**Audit Date:** December 28, 2026  
**Auditor Role:** Adversarial Valuation Source, Math & Assumption Auditor  
**Files Audited (Read-Only):**
- Report: [bloom_energy_phase1_valuation.md](report.md)
- Model Script: [bloom_phase1_model.py](model.py)
- CSV Exports: [historical_financials.csv](data/extended/historical_financials.csv), [bloom_2035_scenarios.csv](data/extended/bloom_2035_scenarios.csv), [competitor_capex_3x3.csv](data/extended/competitor_capex_3x3.csv), [competitor_tco_3x3.csv](data/extended/competitor_tco_3x3.csv), [gas_sensitivity.csv](data/extended/gas_sensitivity.csv)

---

## Section 1: Verification Summary Table

| Audit Category | Verified OK | Minor Issues (`MIN-*`) | Major Issues (`MAJ-*`) | Key Takeaways |
| :--- | :---: | :---: | :---: | :--- |
| **1. SEC Filings & Historical Data (FY18–Q3 26)** | 14 | 4 (`MIN-01`, `MIN-03`, `MIN-04`, `MIN-08`) | 2 (`MAJ-01`, `MAJ-04`) | Headline FY18–FY25 & 9M/Q3 2026 top-line/totals are highly accurate to the thousand; however, **Q3 2026 Product GM (38.4%) & Service GM (21.4%) are Non-GAAP** (true 10-Q GAAP are **37.9%** and **17.8%**), FY2018 Mgmt Unit Cost was `$3,372` (not `$2,864`), and model end-2025 cumulative GW (`2.10 GW`) conflicts with FY2025 10-K (`~1.5 GW`). |
| **2. Script Math & Report-vs-CSV Consistency** | 11 | 5 (`MIN-02`, `MIN-05`, `MIN-06`, `MIN-07`, `MIN-10`) | 0 | Core Wright's Law, CRF, PVIFA, LCOE, 15-yr NPV, and gas-sensitivity Python formulas execute cleanly; however, **10 of 13 rows in Report Section 2C disagree with `bloom_2035_scenarios.csv`** by 0.1–0.3 pp, 2026E revenue (`$4,625M`) exceeds guidance ceiling (`$4.6B`), and 6/7-yr stack swaps trigger stranded Year 12/14 replacements. |
| **3. Technical & Competitor Primary Sources** | 7 | 2 (`MIN-09`, `MIN-11`) | 2 (`MAJ-02`, `MAJ-03`) | EIA Jan 2024 CCGT (`$921/kW`, `6,226 Btu/kWh`) & Aero (`$1,606/kW`, `9,447 Btu/kWh`) CapEx/HR and GridLab/EFG Sept 2025 `$2,000+/kW` CCGT surge verify cleanly; however, **EIA Jan 2024 omitted RICE** (RICE O&M is **2019$** from Feb 2020 EIA), Aero O&M is misattributed, 2023$ overnight costs are mixed with 2026$ nominal Bloom costs, and the **OBBBA 30% Section 48E Fuel Cell ITC (2026–2033)** is completely omitted. |
| **4. Economic & Structural Modeling Logic** | 3 | 0 | 3 (`MAJ-05`, `MAJ-06`, `MAJ-07`) | **Three structural disconnects** must be resolved before Phase 2: (1) P&L vs. TCO Service economics double-count stack savings; (2) Constant-ASP P&L (`45.5%` OM) contradicts TCO-required 35%-GM pricing (`~19%–24%` OM); (3) `$500/kW` install understates full turnkey BTM EPC (`$600–$1,000/kW`) and omits AI prime-power balance-of-system factors (BESS step-load vs. N+1 spare turbines). |
| **TOTAL** | **35** | **11 (`MIN-01`–`MIN-11`)** | **7 (`MAJ-01`–`MAJ-07`)** | **Model math is clean, but 7 major source/policy/structural issues shift margins by up to 27 pp and TCO parity years by 4–6 years.** |

---

## Section 2: Verified Checks Log

Every major dataset, primary filing figure, and mathematical engine below was independently cross-checked against SEC filings, EIA/DOE/GridLab primary publications, and independent Python recomputation:

### 2A. Primary SEC Filings & Corporate Disclosures Verified OK
1. **FY2018–FY2020 Consolidated Revenues**: Verified against BE FY2020 Form 10-K (filed Feb 26, 2021) — FY2018 `$632,648k`, FY2019 `$785,177k` (restated), FY2020 `$794,247k`.
2. **FY2021–FY2023 Consolidated Revenues & Acceptances**: Verified against BE FY2023 Form 10-K — FY2021 `$972,176k` (`1,879` 100kW units = `187.9 MW`), FY2022 `$1,199,125k` (`2,281` units = `228.1 MW`), FY2023 `$1,333,470k` (`2,682` units = `268.2 MW`).
3. **FY2022–FY2023 Mgmt Unit Cost/kW**: Verified `$2,453/kW` (FY2022) and `$2,108/kW` (FY2023) — matches FY2023 10-K disclosure of a `$345/kW` (-14.1%) decline (`345 / 2,453 = 14.06%`). FY2019 (`$2,881/kW`) and FY2020 (`$2,368/kW`, -17.8% YoY) also verified.
4. **Discontinuation of Per-kW Operating Metrics in FY2024 10-K**: Verified verbatim from BE FY2024 Form 10-K Item 7 (*"we will no longer report on these metrics... transitioning from selling our Energy Server system as a standalone product to offering energy and hydrogen solutions"*).
5. **FY2024 & FY2025 Audited Income Statement & Operating Cash Flow**: Verified against BE FY2025 Form 10-K (filed Feb 9, 2026) — FY2024 Total Rev `$1,473,856k` (`$1,473.9M`), FY2025 Total Rev `$2,023,994k` (`$2,024.0M`), FY2025 Product Rev `$1,531,281k` & Product GP `$538,440k` (`35.2%`), FY2025 Operating Cash Flow `+$418.1M` vs. FY2024 `+$92.0M` (`$91,998k`).
6. **9M 2026 & Q3 2026 Headline Filing Figures**: Verified against BE Q3 2026 Form 10-Q (filed Oct 22, 2026) and Q3 2026 Earnings Release:
   - 9M 2026 Total Rev `$3,052,256k` (`$3,052.3M`), Total Cost of Rev `$2,054,036k`, GAAP GP `$998,220k` (`32.7%`), Total OpEx `$518,344k` (`17.0%`), GAAP OpInc `$479,876k` (`15.7%`).
   - Q3 2026 Total Rev `$1,235,837k` (`$1,235.8M`, +138.1% YoY), Product Rev `$1,073,610k`, Total Cost of Rev `$818,733k`, GAAP GP `$417,104k` (`33.8%`), Non-GAAP OpInc `$285.7M` (`23.1%` margin), Non-GAAP GM `34.5%` (reconciling `$9.0M` COGS SBC).
   - Cash & Equivalents `$2,486,702k` (`$2,486.7M`) as of Sep 30, 2026; Basic shares `295,656,689` (`295.7M`) as of Oct 19, 2026; Diluted shares `~324.3M`; 9M 2026 SBC `~$173.5M` (+72.6% YoY vs. `$100.5M`); Total Debt `~$2.62B–$2.78B`.
7. **FY2026 Guidance, Backlog, Capacity & Strategic Deals**: Verified — FY2026 revenue guidance raised to `$4.4B–$4.6B`; Product Backlog `~$6B` (~2.5× YoY) and Total Backlog `~$20B` entering 2026; Fremont capacity expanding `1 GW → 2 GW` by end-2026 (footprint up to `5 GW`); Oracle MSA up to `2.8 GW` (~`1.2 GW` initial); AEP up to `1 GW`; Nebius `328 MW` (`$2.6B` total contract value); Brookfield AI Infrastructure framework expanded from `$5B` (Oct 2025) to `$25B` (June 2026).

### 2B. Technical & Competitor Primary Sources Verified OK
8. **Bloom Energy Server Spec Sheet**: Verified `5,811–7,127 Btu/kWh HHV` and `65%–53% LHV` net AC efficiency across stack life (Bloom Energy Server 5 / 6.5 datasheets).
9. **SOFC Learning Rate & Stack/BoP Literature**: Verified Schoots et al. SOFC manufacturing/system learning rates (`14%–19%`) and DOE/NETL/Strategic Analysis stationary SOFC BoP dominance (`~64%–75%` BoP / `~25%–36%` Stack).
10. **EIA / Sargent & Lundy Jan 2024 Core Capital Costs & Heat Rates**: Verified Case 3 Aeroderivative CT (`211 MW`, `4×54 MW` gross): `$1,606/kW` (2023$ overnight), `9,447 Btu/kWh HHV`; Verified Case 6 CCGT 1×1×1 H-Class (`627 MW`): `$921/kW` (2023$ overnight), `6,226 Btu/kWh HHV`.
11. **GridLab / EFG / Halcyon Sept 2025 AI-Boom Turbine Surge**: Verified *"The New Reality of Power Generation"* (Sept 2025) documenting new CCGT project CapEx surging from `$1,116–$1,427/kW` (2026–27 COD) to **`>$2,000/kW`** (`$2,000–$2,500+/kW`) for late-decade projects.

### 2C. Mathematical Formulas & Cross-File Execution Verified OK
12. **Wright's Law Engine & Implied Blended LRs**: Independently verified `Low LR` (`8.07%`), `Avg LR` (`13.30%`), `High LR` (`17.73%`) over `3.46` doublings (`3.31 → 36.36 GW`), and exact 2035 COGS (`$1,496.51`, `$1,222.48`, `$1,019.63/kW`) and ASP-compression sensitivity (`$2,860/kW` at 50% passthrough = `57.3%` GM; `$1,881/kW` at 35% GM).
13. **CRF, PVIFA, LCOE & 15-Year NPV Engine (Tables 3C, 3D, 3E)**: Independently recomputed every single cell in Table 3C (all 9 competitor rows + all 9 Bloom 35%-GM rows + 3 Constant-Price memo rows), Table 3D (all 27 cells), and Table 3E (`gas_sensitivity.csv`) — **100% exact match** between `bloom_phase1_model.py`, the 3 TCO/CapEx/Gas CSVs, and Report Tables 3C/3D/3E (given the script's hardcoded inputs).
14. **Headline Analytical Ratios**: Verified `32.1%` (`32%`) Bloom vs. Aero fuel savings (`(9447-6415)/9447`), `82.7%` (`83%`) OpEx/kW compression FY18→Q3 26, and `72.6%` 9M 2026 SBC YoY growth.

---

## Section 3: MINOR / SMALL ISSUES

### `MIN-01` — Q3 2026 OpEx Rounded Inputs Break Table 1A Addition & Create MD-vs-CSV OpInc Mismatch
- **Location:** [bloom_phase1_model.py](model.py#L84), [historical_financials.csv](data/extended/historical_financials.csv#L11), [bloom_energy_phase1_valuation.md](report.md#L27)
- **Finding:** Per Bloom's Q3 2026 Form 10-Q, exact Q3 2026 OpEx lines are R&D `$64,146k`, S&M `$52,409k`, G&A `$75,100k` → Total OpEx **`$191,655k` (`$191.7M`)**, yielding exact GAAP Operating Income **`$225,449k` (`$225.4M`)**. However, `bloom_phase1_model.py` hardcodes rounded `64100` and `52400` (`$191.6M`), so `historical_financials.csv` outputs `OpInc_$M = 225.5`, while Report Table 1A prints `Total OpEx = $191.6` alongside `OpInc = +$225.4` (so `417.1 - 191.6 = 225.5 ≠ 225.4`).
- **Recommended Fix:** Replace `64100, 52400, 75100` in `bloom_phase1_model.py` with exact 10-Q figures (`64146, 52409, 75100`), updating Total OpEx to `$191.7M` and GAAP OpInc to `+$225.4M` consistently across both CSV and report.

### `MIN-02` — Report Section 2C Table Disagrees With `bloom_2035_scenarios.csv` Across 10 of 13 Rows
- **Location:** [bloom_energy_phase1_valuation.md](report.md#L81-L93) vs. [bloom_2035_scenarios.csv](data/extended/bloom_2035_scenarios.csv#L2-L31)
- **Finding:** `Blended GM%` and `OpEx (% Rev)` in Report Table 2C systematically diverge by `0.1–0.3 pp` from the exported CSV (likely transcribed from an earlier draft before a model tweak), even though `GAAP OpMargin%` matches:
  - **2026E Anchor:** MD `34.5%` GM / `17.1%` OpEx vs. CSV `34.6%` / `17.2%`
  - **2028 (Low/Avg/High):** MD `39.8% / 43.3% / 46.3%` GM & `12.1%` OpEx vs. CSV `40.0% / 43.4% / 46.4%` GM & `12.2%` OpEx
  - **2030 (Low/Avg/High):** MD `43.3% / 48.6% / 53.0%` GM & `10.3%` OpEx vs. CSV `43.5% / 48.9% / 53.3%` GM & `10.6%` OpEx
  - **2032 (Low/Avg/High):** MD `45.6% / 52.1% / 57.2%` GM & `9.9%` OpEx vs. CSV `45.7% / 52.2% / 57.3%` GM & `10.0%` OpEx
- **Recommended Fix:** Regenerate Table 2C directly from `bloom_2035_scenarios.csv` (after resolving `MAJ-01`, `MAJ-05`, and `MAJ-06`).

### `MIN-03` — FY2018 Management Unit Cost (`$2,864/kW`) Contradicts FY2020 10-K (`$3,372/kW`)
- **Location:** [bloom_phase1_model.py](model.py#L18), [historical_financials.csv](data/extended/historical_financials.csv#L2), [bloom_energy_phase1_valuation.md](report.md#L42) & [L54](report.md#L54)
- **Finding:** Bloom's FY2020 Form 10-K Item 7 reports FY2018 `Product costs of product accepted (per kW)` as **`$3,372/kW`** (with FY2019 at `$2,881/kW`, and `$2,864` appearing in restatement schedules for FY2019 rather than FY2018). Replacing `$2,864` with `$3,372` raises Bloom's realized 2018→2023 management unit-cost learning rate from `15.7%` to **`23.1%`** (+7.4 pp). (Does not affect Wright's Law projections, which anchor to GAAP COGS/kW.)
- **Recommended Fix:** Verify FY2018 vs. FY2019 exact restated table in BE FY2020 10-K Item 7, correct FY2018 to `$3,372/kW`, and update the Section 1C realized unit-cost LR figure.

### `MIN-04` — 9M 2026 Product & Service Gross Margins Marked `*n/d*` Despite 10-Q Segment Cost Disclosures
- **Location:** [bloom_energy_phase1_valuation.md](report.md#L26), [bloom_phase1_model.py](model.py#L70-L75)
- **Finding:** Table 1A marks 9M 2026 `Prod GM%` and `Svc GM%` as `*n/d*`, even though Bloom's Q3 2026 Form 10-Q Condensed Consolidated Statements of Operations disaggregate Cost of Revenue into Product, Installation, Service, and Electricity for both the 3-month and 9-month periods (as confirmed for Q3: `$666,978k` Product, `$88,954k` Installation, `$55,508k` Service, `$7,293k` Electricity).
- **Recommended Fix:** Pull the 4 exact 9M 2026 Cost of Revenue lines from the Q3 2026 10-Q and populate exact GAAP 9M 2026 segment margins in both script and report.

### `MIN-05` — 2026E Model Revenue (`$4,625M`) Exceeds FY2026 Guidance Ceiling (`$4.6B`) and Script Comment (`$4,500M`)
- **Location:** [bloom_phase1_model.py](model.py#L142), [L198-L200](model.py#L198-L200); [bloom_2035_scenarios.csv](data/extended/bloom_2035_scenarios.csv#L2); [bloom_energy_phase1_valuation.md](report.md#L64)
- **Finding:** Report Section 2A states `1.21 GW (FY26E midpoint $4.5B rev)`, and the script comment checks `520 + 0.06 * 4500 = $790M (~17.6%)`. Yet the script's 2026E P&L generates **`$4,625M` revenue** (`$3,932.5M` Product + `$314.6M` Install + `$338.1M` Service + `$40M` Elec — above the `$4.6B` top of guidance!) and `$798M` OpEx (`17.2%`), mainly because `avg_fleet_gw × $125` yields `$338M` Service Rev vs. actual 9M 2026 annualized run-rate of `$265M` (`$198.5M × 4/3`).
- **Recommended Fix:** Calibrate 2026E Service (`~$266M`), Install (`~6.5%` of Product per 9M26), and Product volume (`~1.19–1.20 GW` at `$3,250/kW`) so 2026E Total Revenue lands exactly on `$4,500M` midpoint.

### `MIN-06` — Bloom Heat Rate (`6,415 Btu/kWh`) Misdescribed as Arithmetic Midpoint of `5,811–7,127`
- **Location:** [bloom_phase1_model.py](model.py#L289), [bloom_energy_phase1_valuation.md](report.md#L107)
- **Finding:** The script comment calls `6,415` the `"Midpoint of 5,811 - 7,127 Btu/kWh HHV"`. Mathematically, `(5,811 + 7,127)/2 = 6,469 Btu/kWh` (+54 Btu/kWh, or `+$0.24/MWh` at `$4.50/MMBtu` gas). `6,415 Btu/kWh` is actually the heat rate at the arithmetic mean LHV efficiency of `59.0%` (`3,412.14 / 0.59 × 1.109 = 6,414.5`, equivalent to the harmonic mean of `5,811` and `7,127`).
- **Recommended Fix:** Clarify the label to `"Mean-efficiency equivalent (59% LHV / 53.2% HHV; harmonic mean of 5,811–7,127 Btu/kWh)"` or use the time-averaged heat rate `6,469 Btu/kWh` (`+$0.24/MWh`).

### `MIN-07` — Minor Rounding & Range-Label Clips Across Tables 3B and Section 4
- **Location:** [bloom_energy_phase1_valuation.md](report.md#L128), [L178](report.md#L178) vs. [competitor_capex_3x3.csv](data/extended/competitor_capex_3x3.csv#L23)
- **Finding:** (a) Table 3B shows `CCGT — Med` Low LR 2035 spread as `+$1,216` (`2,802 - 1,586`), whereas `competitor_capex_3x3.csv` outputs `1217.0` from exact unrounded floats (`2,802.32 - 1,585.50 = 1,216.82 → 1,217`); (b) Section 4 bullet 4 states constant `$3,750/kW` customer TCO `"stalls at $94–$98/MWh"`, whereas exact model range across all three LR scenarios (2026–2035) is `$93.5–$99.3/MWh` (`$95.2–$97.8/MWh` under Avg LR).
- **Recommended Fix:** Align Table 3B spread to `+$1,217` (noting exact Med CCGT `$1,585.5/kW`) and tighten Section 4 text to `"$95–$98/MWh (Avg LR; $94–$99/MWh across all LR cases)"`.

### `MIN-08` — Market Snapshot Timestamp & Recourse vs. Non-Recourse Debt Split
- **Location:** [bloom_energy_phase1_valuation.md](report.md#L6)
- **Finding:** Late-December 2026 closing price for BE was reported at `$212.42` (intraday `$211.35–$220.74`, so `$214.14` is plausible prior-day/intraday but lacks a close/intraday qualifier). Additionally, `Total Debt ~$2.78B` aggregates recourse convertible senior notes with non-recourse PPA/financing obligations; in Phase 2, convertible notes require explicit if-converted dilution vs. debt treatment to avoid double-counting against `324.3M` diluted shares.
- **Recommended Fix:** Note exact close date/price and disaggregate recourse convertible debt vs. non-recourse project debt from the Q3 2026 10-Q debt footnote before Phase 2 EV modeling.

### `MIN-09` — CCGT O&M (`$12.69/kW-yr` FOM, `$3.57/MWh` VOM) Drawn From EIA Multi-Shaft Case Rather Than 1×1×1 Single-Shaft Case 6
- **Location:** [bloom_energy_phase1_valuation.md](report.md#L109-L110), [bloom_phase1_model.py](model.py#L253-L254)
- **Finding:** Table 3A benchmarks `Combined-Cycle GT (1×1 H-Class, 627 MW)` (EIA Jan 2024 Case 6), but `$12.69/kW-yr` FOM and `$3.57/MWh` VOM are from EIA's **multi-shaft** CCGT configuration (and `$3.45` is an arbitrary midpoint of `$3.33–$3.57`). Impact on CCGT LCOE is negligible (`<$0.5/MWh`), but configuration and O&M should match the exact EIA case.
- **Recommended Fix:** Pull exact Case 6 (`627 MW` 1×1×1 H-Class) FOM and VOM from EIA Jan 2024 Table 1/2 so all 4 CCGT parameters come from the identical case.

### `MIN-10` — Stack-Swap Horizon Edge Distortion Inside Fixed 15-Year BoP Life (Year 12 & Year 14 Stranded Swaps)
- **Location:** [bloom_phase1_model.py](model.py#L328-L336)
- **Finding:** Because `bloom_tco()` triggers a full stack replacement whenever `t < 15`, a 7-year stack life (High LR 2035) executes swaps at **Year 7 and Year 14** — charging 100% of a brand-new 7-year stack for just **1 remaining year** of BoP life (6/7ths stranded residual value = **`+$0.98/MWh` artificial penalty**). Similarly, a 6-year stack life (Avg LR 2030/2035) swaps at **Year 6 and Year 12**, leaving 3/6ths stranded at Year 15 (**`+$0.92/MWh` penalty**).
- **Recommended Fix:** Either credit linear unamortized salvage value of the final stack at Year 15, or levelize stack replacements independently via `Swap_Cost × CRF(r, stack_life)` (which eliminates artificial divisibility jumps at `N = 15`).

### `MIN-11` — Ambiguous Contract-Value Framing on Nebius (`328 MW`) & Minor Historical Citation Drift
- **Location:** [bloom_energy_phase1_valuation.md](report.md#L18), [L62](report.md#L62) vs. [historical_financials.csv](data/extended/historical_financials.csv#L2)
- **Finding:** (a) FY2018 source reads `BE FY2020 10-K, Restated` in MD vs. `BE FY2018/FY2020 10-K (Restated)` in CSV; (b) Section 2A cites `Nebius (~328 MW)` without noting its headline `$2.6B` multi-year total contract value (`~$7,927/kW` inclusive of long-term service/power obligations, not standalone equipment ASP).
- **Recommended Fix:** Standardize FY2018 citation and briefly note that `$2.6B / 328 MW` Nebius figure is total multi-year product + service value.

---

## Section 4: MAJOR / BIG ISSUES

### `MAJ-01` — Q3 2026 Non-GAAP Segment Gross Margins (`38.4%` Product, `21.4%` Service) Mislabeled as GAAP and Used to Anchor 2026–2035 GAAP Forecasts
- **Location:** [bloom_energy_phase1_valuation.md](report.md#L27), [L37](report.md#L37), [L50](report.md#L50), [L81-L93](report.md#L81-L93); [bloom_phase1_model.py](model.py#L79-L81), [L154-L156](model.py#L154-L156), [L191](model.py#L191)
- **Audit Proof:** Primary verification of Bloom Energy's **Q3 2026 Form 10-Q** (filed Oct 22, 2026) and Q3 2026 Earnings Release proves that **`38.4%` Product GM** and **`21.4%` Service GM** are **Non-GAAP** figures (excluding `~$9.0M` of COGS stock-based compensation and adjustments; total Q3 Non-GAAP GM was `34.5%` vs. GAAP `33.8%`). Actual Q3 2026 10-Q **GAAP** Cost of Revenue lines are:
  - **Product:** Rev `$1,073,610k` − COGS `$666,978k` = **GAAP Product GM `37.88%` (`37.9%`)** *(−52 bps below model's `38.4%`)*
  - **Service:** Rev `$67,557k` − COGS `$55,508k` = **GAAP Service GM `+17.84%` (`+17.8%`)** *(−356 bps below model's `+21.4%`!)*
  - **Installation:** Rev `$84,855k` − COGS `$88,954k` = **GAAP Installation GM `-4.83%`**
  - **Electricity:** Rev `$9,815k` − COGS `$7,293k` = **GAAP Electricity GM `+25.70%`**
  - *(Sum check: `$666,978 + $88,954 + $55,508 + $7,293 = $818,733k`, exact to the dollar thousand.)*
- **Quantified Impact:**
  - Table 1A mixes **FY2018–FY2025 GAAP** segment GMs with **Q3 2026 Non-GAAP** segment GMs without disclosure, artificially exaggerating the Q3 2026 Service GM inflection (`+10.0%` FY25 GAAP → `+17.8%` Q3 26 GAAP, not `+21.4%`).
  - `TOTAL_C0` (`$2,002/kW`) is actually Non-GAAP COGS/kW; true Q3 2026 GAAP Product COGS/kW at `$3,250` ASP is **`$2,019/kW`** (`+$17/kW`, adding `+$0.27/MWh` to 2035 Bloom LCOE).
  - Section 2C projects **"GAAP OpMargin%"** using Non-GAAP gross margins (`38.4%` Prod / `21.4%` Svc) minus GAAP OpEx — **overstating 2026 GAAP Service GM by +3.6 pp and 2035 GAAP Service GM by +2.5 pp** (`44.6%` modeled vs. `42.1%` true GAAP under Avg LR).
- **Options for User Discussion:**
  - **Option A (Recommended — Pure GAAP Baseline):** Anchor Table 1A, `C0` (`$2,019/kW`), and Section 2C Service GM (`17.8%`) strictly to audited **GAAP** 10-Q figures so SBC is never dropped from manufacturing/service economics.
  - **Option B (Dual GAAP / Non-GAAP Track):** Keep Non-GAAP (`38.4%` / `21.4%`) for cash manufacturing unit economics in Wright's Law, explicitly label it Non-GAAP, and add back SBC explicitly in the Phase 2 GAAP P&L and FCF/dilution model.

---

### `MAJ-02` — Complete Omission of the Statutory 30% Section 48E Fuel Cell ITC (Restored for Natural Gas by OBBBA, July 2025)
- **Location:** [bloom_energy_phase1_valuation.md](report.md#L101-L163), [bloom_phase1_model.py](model.py#L285-L348)
- **Audit Proof:** Under the **One Big Beautiful Bill Act (OBBBA)** enacted in July 2025, Congress explicitly amended **IRC Section 48E** to eliminate the net-zero GHG requirement for qualified fuel cell property beginning construction after **December 31, 2025**. Natural-gas fuel cells (including Bloom Energy Servers) qualify for a **flat 30% Investment Tax Credit (ITC)** — **exempt from Prevailing Wage & Apprenticeship (PWA) requirements** — following the statutory non-wind/solar phase-out schedule:
  - **2026–2033 construction start:** **30.0% ITC**
  - **2034 construction start:** **22.5% ITC** (75% of full rate)
  - **2035 construction start:** **15.0% ITC** (50% of full rate)
  - **2036+ construction start:** **0.0% ITC** (phased out)
  - Competing Aeroderivative GTs, RICE, and CCGTs receive **0% ITC**.
- **Quantified Impact (Bloom Avg LR @ 35% Prod GM, `$4.50/MMBtu` Base Gas, 90% CF, 8% WACC):**

| ITC Treatment | 2026 Eff. CapEx | 2026 LCOE | 2030 LCOE | 2033 LCOE | 2035 LCOE | Parity vs. Aero Med (`$78.8`) | Parity vs. Aero Low (`$74.0`) | Parity vs. RICE Med (`$71.7`) | Parity vs. RICE High (`$75.0`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **No ITC (Current Model)** | `$3,580/kW` | `$95.3/MWh` | `$81.4/MWh` | `$76.9/MWh` | `$74.9/MWh` | **2032** | `>2035` | `>2035` | **2035** |
| **25% Net Eff. ITC*** | `$2,685/kW` | **`$82.0/MWh`** | **`$71.1/MWh`** | **`$67.6/MWh`** | `$70.5/MWh` | **2027** *(−5 yrs)* | **2029** | **2030** | **2029** *(−6 yrs)* |
| **30% Gross Statutory ITC** | `$2,506/kW` | **`$79.4/MWh`** | **`$69.1/MWh`** | **`$65.8/MWh`** | `$69.6/MWh` | **2027** *(−5 yrs)* | **2028** | **2029** | **2028** *(−7 yrs)* |

*\*25% Net Effective models a 30% statutory ITC discounted for ~5–8% transferability/tax-equity friction and the 50% MACRS depreciable basis reduction (stepping down proportionally in 2034 to 18.75% and 2035 to 12.5%).*
- **Strategic Implication:** Omitting Section 48E makes Bloom look dramatically less competitive in US commercial procurement during **2026–2033** (understating Bloom's near-term pricing power and win rate), while also hiding a critical **2034–2036 ITC cliff** where Bloom's US customer LCOE jumps `+$7.3/MWh` (`$67.6 → $74.9/MWh`) upon expiration!
- **Options for User Discussion:**
  - **Option A (Recommended — Dual View):** Keep **Unsubsidized TCO** as the fundamental international / post-2035 benchmark AND add a parallel **US Post-48E ITC Commercial TCO** table (`25%` net effective through 2033, step-down in 2034–2035, 0% in 2036+) to properly drive 2026–2035 US market share in Phase 2.
  - **Option B:** Keep unsubsidized TCO as headline and apply Section 48E as an explicit US demand/margin tailwind in Phase 2.

---

### `MAJ-03` — Mixed Dollar Vintages (2019$ / 2023$ / 2026$), Misattributed EIA Sources (RICE Absent From Jan 2024 EIA; Aero O&M Wrongly Cited), and Baseload Overhaul Distortion
- **Location:** [bloom_energy_phase1_valuation.md](report.md#L103-L111), [bloom_phase1_model.py](model.py#L240-L266)
- **Audit Proof:** Four distinct primary-source and dollar-vintage errors compound inside Table 3A:
  1. **EIA Jan 2024 Omitted RICE Entirely (RICE O&M Is Actually 2019$):** Sargent & Lundy's **January 2024** EIA report did **not** include an Internal Combustion Engine (RICE) case. The model's RICE FOM (`$35.16/kW-yr`) and VOM (`$5.69/MWh`) are copied verbatim from **EIA/Sargent & Lundy February 2020 (Case 4, 4 × 5.6 MW)** — expressed in **2019 dollars**! Leaving 2019$ O&M uninflated against 2026$ Bloom figures understates RICE O&M by **~27%** (2019→2026 CPI/industrial cost inflation).
  2. **RICE Heat Rate Optimism:** The model uses `7,800 Btu/kWh HHV` (ISO full-load large-bore spec before parasitic/ambient derating), whereas EIA Feb 2020 Case 4 is **`8,295 Btu/kWh`** and EIA *Electric Power Annual* fleet-tested gas ICE average is **`8,800–9,000 Btu/kWh`**.
  3. **Aero GT O&M Misattributed & Peaker-vs-Baseload Misaligned:** Table 3A cites `EIA/Sargent & Lundy Jan 2024` for Aero GT `$35.00/kW-yr` FOM and `$8.00/MWh` VOM. Actual EIA Jan 2024 Case 3 (`211 MW` Aero CT) reports **`$9.56/kW-yr` FOM and `$5.70/MWh` VOM** — calibrated for *peaking* dispatch! Conversely, running aviation-derived turbines (e.g., LM2500/LM6000) at **90% CF baseload** triggers 25,000-hr hot-section swaps every **3.2 years** and 50,000-hr depot overhauls every **6.3 years**, where commercial BTM baseload LTSAs typically run **`$12–$18/MWh`** (plus `$25–$35/kW-yr` FOM).
  4. **2023$ Overnight CapEx Mixed With 2026$ Nominal Dollars & Real WACC:** EIA Jan 2024 Low CapEx (`$1,606/kW` Aero, `$921/kW` CCGT) are **2023$ overnight** costs — excluding both **2023→2026 inflation (~10%)** and **Interest During Construction / AFUDC (~8–12%** on 2–3 yr CCGT builds). Meanwhile Bloom's 2026 anchor (`$2,002/kW`) and High competitor CapEx are in **2025–2026 nominal dollars**, and all technologies are discounted at an **8.0% Real WACC**.
- **Quantified Impact (Base Gas `$4.50/MMBtu`, 90% CF, 8% WACC):**
  - **RICE Low LCOE:** `$68.4` → **`$73.5/MWh` (`+$5.1/MWh`)** after indexing 2019$ O&M (+27%) and 2023$ Low CapEx (+10%) to 2026$.
  - **RICE Med LCOE:** `$71.7` → **`$75.6/MWh` (`+$3.9/MWh`)** on 2026$ O&M/CapEx alone, and **`$77.8/MWh` (`+$6.1/MWh`)** if using EIA's `8,295 Btu/kWh` heat rate — flipping unsubsidized Bloom Avg LR vs. RICE Med from **`>2035` (No Parity) to `2033` parity**!
  - **Aero GT Med LCOE:** `$78.8` drops to **`$73.2/MWh` (`-$5.5/MWh`)** if using literal EIA Jan 2024 Case 3 peaking O&M (`$9.56/$5.70`), OR rises to **`$85.7/MWh` (`+$7.0/MWh`)** under realistic 90% CF baseload LTSA (`$14/MWh` VOM + 2026$ Low CapEx) — pulling unsubsidized Bloom Avg LR parity forward from **2032 to 2029**!
  - **CCGT Low LCOE:** `$43.5` → **`$46.1/MWh` (`+$2.7/MWh`)** with 2026$ inflation (+10%) and 10% IDC (still far cheaper than Bloom).
- **Options for User Discussion:**
  - **Option A (Recommended):** Re-index ALL competitor CapEx and O&M inputs to a uniform **2026 Real USD** basis (adding ~10% inflation to 2023$ EIA Low CapEx, ~27% to 2019$ RICE O&M, and ~10% IDC to CCGT), fix all citations, and explicitly use **baseload (90% CF) BTM LTSA O&M** (`$12–$15/MWh` Aero VOM, `~$8/MWh` RICE VOM) rather than EIA peaking tables.
  - **Option B:** Retain literal EIA figures for Low CapEx/O&M only after inflating all dollar vintages to 2026$ and adding a separate Baseload LTSA sensitivity row.

---

### `MAJ-04` — Unverified Post-2023 ASP Assumption (`$3,250/kW`) & 40% Discrepancy Between Model Cumulative GW (`2.10 GW`) and FY2025 10-K Disclosure (`~1.5 GW`)
- **Location:** [bloom_energy_phase1_valuation.md](report.md#L35), [L48-L51](report.md#L48-L51), [L64](report.md#L64); [bloom_phase1_model.py](model.py#L56-L86), [L93](model.py#L93), [L153-L157](model.py#L153-L157)
- **Audit Proof:** Because Bloom discontinued MW acceptance disclosures after FY2023, the model's entire post-2023 unit-cost curve rests on an assumed ASP glidepath (`$3,636/kW` FY23 audited → `$3,400` FY24 → `$3,300` FY25 → `$3,250` Q3 26). That glidepath implies `319 MW` (FY24) + `464 MW` (FY25) + `1.32 GW` (end-2023) = **`2.10 GW` cumulative deployed at end-2025** (`Q0 = 3.31 GW` at end-2026). **However, Bloom's FY2025 Form 10-K (filed Feb 9, 2026) explicitly states Bloom had deployed approximately `1.5 GW` globally** (including `~682 MW` in South Korea) — **40% lower than the model's `2.10 GW`**!
- **Why This Matters (Two Materially Opposite Sensitivities):**
  1. **Bear Risk — Higher Actual 2024–2026 ASP & Starting COGS (`C0`):** If actual Product ASP during the AI power crunch stayed near FY2023's audited **`$3,636/kW`** (plausible given pricing power, microgrid/800V DC bundling, and the lower MW implied by the FY25 10-K `~1.5 GW` footprint), then true Q3 2026 GAAP Product COGS/kW is **`$2,259/kW`** (not `$2,002/kW`, **+`$257/kW` higher**!). Under that anchor:
     - Realized 2018→Q3 2026 GAAP learning rate drops from `17.1%` to **`14.0%`** (making the model's `17.7%` High LR scenario significantly faster than realized history).
     - **2035 Avg LR Bloom LCOE rises by `+$4.11/MWh`** (`$74.9 → $79.0/MWh`), pushing unsubsidized Aero Med (`$78.8`) and RICE High (`$75.0`) parity **past 2035**!
  2. **Bull Risk — Lower Cumulative Starting Base (`Q0`):** Conversely, if ASP really is `$3,250/kW` and the `1.5 GW` FY25 10-K figure reflects active-fleet retirements / smaller pre-2018 cumulative shipments (`Q0 = 2.71 GW` at end-2026 instead of `3.31 GW`), reaching `36.36 GW` yields **3.73 doublings** instead of `3.46`, reducing 2035 Avg LR LCOE by **`-$1.25/MWh`** (`$74.9 → $73.7/MWh`).
- **Options for User Discussion:**
  - **Option A (Recommended):** Reconcile the `1.5 GW` FY25 10-K figure explicitly (active fleet vs. cumulative manufactured) and add a **2026 Starting ASP Sensitivity (`$3,250` vs. `$3,636/kW`)** since `C0` directly scales every 2026–2035 COGS and TCO line linearly.
  - **Option B:** Anchor base-case 2026 ASP conservatively to **`$3,500/kW`** (midpoint of FY23 audited `$3,636` and assumed `$3,250`) until management discloses updated MW volumes.

---

### `MAJ-05` — Severe Internal Contradiction Across Bloom's Service Economics (Section 1B vs. Section 2C P&L vs. Section 3C TCO)
- **Location:** [bloom_energy_phase1_valuation.md](report.md#L37), [L81-L93](report.md#L81-L93), [L109-L111](report.md#L109-L111); [bloom_phase1_model.py](model.py#L186-L193), [L291-L343](model.py#L291-L343)
- **Audit Proof:** The Phase 1 model embeds **three mutually incompatible service cost/revenue structures** in the same document:
  1. **Section 1B Narrative Cross-Check:** Asserts standalone service pricing is **`$280–$300/kW-yr`** with Service COGS of **`$212–$232/kW-yr`** (`$112/kW-yr` amortized stack + `$100–$120/kW-yr` field O&M).
  2. **Section 2C P&L (`bloom_phase1_model.py`):** Sets Service Revenue flat at **`$125/kW-yr`** forever (anchored to fleet-blended FY25 `$228M / 1.87 GW = $122/kW-yr`, which is diluted by SK ecoplant / self-serviced international units!), while dropping Service COGS from `$98/kW-yr` (2026) to `$69/kW-yr` (2035 Avg LR) — letting Bloom retain **100% of stack cost declines** and expand Service GM to **`39.0%–49.4%`**!
  3. **Section 3C Customer TCO (`bloom_tco()`):** Charges customers only **`$45/kW-yr`** non-stack FOM + stack swaps priced at a **fixed 25% Service GM** (`Stack COGS / 0.75 + $60/kW` labor), resulting in annualized customer service spend of **`$105.5/kW-yr` in 2026 falling to `$84.9/kW-yr` in 2035** (`$71.5/kW-yr` in High LR)!
- **Quantified Impact:**
  - The model **double-counts Wright's Law stack savings**: Section 3C passes 100% of stack savings through to *customers* at a capped 25% Service GM (driving lower LCOE and earlier TCO parity), while Section 2C simultaneously keeps 100% of those exact same stack savings for *Bloom shareholders* at a flat `$125/kW-yr` fee (generating `~$1.9B` of 2035 Service Gross Profit at `44.6%` GM vs. `~$0.85B` at TCO-consistent `$100/kW-yr` & `25%` GM — a **`>$1.0B` annual gross profit contradiction**!).
  - Furthermore, if US AI datacenter contracts carry `$200–$280/kW-yr` standalone service fees (Section 1B), then Section 3C's `$105.5/kW-yr` (`$13.4/MWh`) **understates actual 2026 Bloom customer service LCOE by `$12–$22/MWh`**! Conversely, if `$105.5/kW-yr` is right, Section 1B's `$280–$300/kW-yr` cross-check is wrong and needs removal.
- **Options for User Discussion:**
  - **Option A (Recommended):** Build a single, unified **Service Contract Sub-Model** distinguishing (i) legacy/Korean partner fleet (`~$125/kW-yr` blended) vs. (ii) full-scope US BTM AI service contracts (consistent between P&L Service Revenue/GM and Customer TCO O&M + Swaps), with explicit savings-sharing (e.g., 25%–35% steady-state Service GM).
  - **Option B:** Keep Section 3C's bottom-up Service TCO (`$45` FOM + swaps @ 25%–30% GM) as the canonical US full-service price, delete the contradictory `$280–$300/kW-yr` claim in Section 1B, and cap Section 2C P&L Service GM at 25%–30% on post-2026 cohorts.

---

### `MAJ-06` — P&L Margin Illusion: Constant-ASP (`45.5%` OpMargin) Is Economically Incompatible With TCO-Required Pricing (`~19%–24%` OpMargin)
- **Location:** [bloom_energy_phase1_valuation.md](report.md#L79-L97), [L140](report.md#L140), [L178](report.md#L178); [bloom_phase1_model.py](model.py#L177-L202)
- **Audit Proof:** Section 2C prominently displays 2035 **GAAP Operating Margins of `38.1%` / `45.5%` / `51.1%`** (`$8.3B–$11.1B` OpInc) assuming constant `$3,250/kW` Product ASP and constant `$125/kW-yr` Service Revenue. Yet Section 3C's own memo row proves that at constant pricing (`$3,750/kW` installed), Bloom's LCOE stalls at `$95.2/MWh` in 2035 — losing to **every** Aeroderivative, RICE, and CCGT regime! All TCO parity years in Section 3D depend on Bloom cutting equipment ASP to a **35% Product GM floor** (`$1,881/kW` in 2035 Avg LR).
- **Quantified Impact (2035 Avg LR, 5.0 GW/yr Volume):**

| 2035 P&L Regime (Avg LR) | Total Revenue | Gross Profit (GM%) | OpEx (% Rev) | **Operating Income (OM%)** | Δ OpInc vs. Sec 2C |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Section 2C Constant ASP (`$3,250/kW`, Model Svc)** | `$21,822M` | `$12,045M` (`55.2%`) | `$2,116M` (`9.7%`) | **`$9,929M` (`45.5%`)** | *Baseline* |
| **35% Prod GM + Model `$125` Svc (True GAAP Svc GM)** | `$14,429M` | `$5,093M` (`35.3%`) | `$1,672M` (`11.6%`) | **`$3,420M` (`23.7%`)** | **`-$6,509M` (−66%)** |
| **Fully TCO-Consistent (35% Prod GM + 25% Svc GM @ `$100/kW`)** | `$13,582M` | `$4,156M` (`30.6%`) | `$1,622M` (`11.9%`) | **`$2,534M` (`18.7%`)** | **`-$7,395M` (−74%)** |

- **Options for User Discussion:**
  - **Option A (Recommended):** Replace (or pair) Section 2C's Constant-ASP P&L with a **TCO-Consistent P&L** (showing both `35% Product GM` and `50/50 Savings Pass-Through` side by side), so Phase 2 valuation cannot accidentally anchor to unsustainable 45%–51% operating margins alongside share-winning 5 GW/yr volume.
  - **Option B:** Model **dynamic competitive pricing** in Phase 2 where Bloom prices at a capped spread to competing Aero GT / RICE TCO (capturing excess margin during 2026–2029 scarcity and compressing toward 35%–40% Product GM as turbine backlogs normalize).

---

### `MAJ-07` — Understated Turnkey BTM Installation Cost (`$500/kW`) and Omitted AI Datacenter Prime-Power Balance-of-System Factors
- **Location:** [bloom_energy_phase1_valuation.md](report.md#L95), [L101-L111](report.md#L101-L111); [bloom_phase1_model.py](model.py#L158)
- **Audit Proof:**
  1. **Turnkey Site Installation (`$500/kW`) Too Low for Full BTM EPC:** Bloom's own audited Installation Revenue/kW ran `$511–$844/kW` in FY2018–FY2021 at **persistently negative gross margins (`-1%` to `-40%` across every period FY2018–Q3 2026)** — meaning Bloom's actual install *cost* per self-installed kW exceeded `$600–$1,100/kW`. The drop in company-wide Installation Rev/kW to `$257–$440/kW` in FY2022–Q3 2026 reflects customer/partner self-performed EPC (SK ecoplant, utilities, hyperscalers), NOT lower true turnkey EPC costs. Full BTM site EPC (concrete pads, gas lateral/PRV, MV transformers/switchgear, paralleling controls, commissioning) typically runs **`$600–$1,000/kW`** (especially on 100+ MW AI campuses).
  2. **Omitted AI Datacenter Prime-Power Engineering Asymmetries (Cutting Both Ways):**
     - *Disfavors Bloom:* High-temperature SOFCs cannot absorb instantaneous MW-scale AI GPU training step-load transients without a **BESS / ultracapacitor ride-through buffer** (`+$100–$200/kW` installed) unless grid-paralleled.
     - *Favors Bloom:* Modular 300 kW Energy Server blocks achieve 99.99%+ islanded uptime with **~5–10% N+1 modular redundancy**, whereas 35–55 MW aeroderivative turbines require **~15–25% N+1 spare installed capacity** to maintain continuous load during 48-hr hot-section swaps (`+$350–$600/kW` effective CapEx on Aero GT!), PLUS Bloom requires near-zero water and avoids Title V / NOx / SCR air-permitting bottlenecks in non-attainment metro basins.
- **Quantified Impact:**
  - Raising Bloom turnkey site installation from `$500/kW` to **`$800/kW`** increases Bloom's 2035 Avg LR LCOE by **`+$4.45/MWh`** (`$74.9 → $79.4/MWh`), eliminating unsubsidized parity vs. Aero Med (`$78.8`) and RICE High (`$75.0`)!
  - Conversely, adding `15–20%` N+1 spare capacity to islanded Aero GT (`+$300–$400/kW`) adds **`+$3.6–$4.8/MWh`** to Aero GT LCOE, largely offsetting Bloom's higher EPC + BESS buffer.
- **Options for User Discussion:**
  - **Option A (Recommended):** Benchmark Bloom's turnkey BTM EPC at **`$700–$800/kW`** (with a `+$150/kW` BESS transient buffer sensitivity for islanded AI sites), AND symmetrically include **`N+1` redundancy (`+15%` CapEx for Aero GT, `+10%` for RICE, `+5%` for Bloom)** for true islanded AI prime-power TCO.
  - **Option B:** Retain `$500/kW` for grid-paralleled C&I sites, and clearly footnote that islanded hyperscale AI deployments add EPC/BESS for Bloom and N+1 spare turbines/SCR for combustion rivals.


---

## Section 5: Minor Issues Resolution Log

**Resolution Date:** December 28, 2026  
**Scope:** Resolved all 11 Minor Issues (`MIN-01`–`MIN-11`) cleanly across [bloom_phase1_model.py](model.py), all 5 regenerated CSVs, and [bloom_energy_phase1_valuation.md](report.md). All 7 Major Issues (`MAJ-01`–`MAJ-07`) remain **strictly untouched** pending user design decisions.

| Issue ID | Status | Resolution Applied |
| :--- | :---: | :--- |
| **`MIN-01`** | **FIXED** | Updated Q3 2026 OpEx in `bloom_phase1_model.py` to exact Q3 2026 Form 10-Q figures (`rd: 64146, sm: 52409, ga: 75100` → `$191.7M` Total OpEx, `+$225.4M` GAAP OpInc) and synced Report Table 1A (`417.1 - 191.7 = 225.4`) identically with `historical_financials.csv`. |
| **`MIN-02`** | **FIXED** | Re-ran `bloom_phase1_model.py` and synced every cell of Report Table 2C (`Blended GM%`, `OpEx % Rev`, `GAAP OpMargin%`, COGS/kW, installed prices) 100% identically to `bloom_2035_scenarios.csv` with zero transcription drift. |
| **`MIN-03`** | **FIXED** | Verified FY2018 Management Unit Cost (`$3,372/kW`, BE FY2020 10-K Item 7), updated `reported_unit_cost_kw` for FY2018 in `bloom_phase1_model.py`, regenerated `historical_financials.csv`, and updated Table 1B (`$3,372/kW`, gap footnote `$105–$766/kW`) and Section 1C's realized 2018→2023 unit-cost learning rate (`15.7%` → **`23.1%`**). |
| **`MIN-04`** | **FIXED** | Pulled exact 9M 2026 disaggregated Cost of Revenue from BE Q3 2026 Form 10-Q (`prod_cogs: 1690167`, `inst_cogs: 176863`, `svc_cogs: 165320`, `elec_cogs: 21686`; sum = `$2,054,036k` exact), populated `bloom_phase1_model.py` & `historical_financials.csv`, and replaced `*n/d*` in Report Table 1A with audited GAAP `36.5%` Product GM and `+16.7%` Service GM. |
| **`MIN-05`** | **FIXED** | Corrected the misleading 2026E OpEx/revenue script comment (`$4,500M` → `$4,625M` modeled revenue, `$798M` / `17.2%` OpEx) and added concise footnotes in Sections 2A & 2C clarifying that baseline 2026E revenue slightly exceeds `$4.4B–$4.6B` guidance due to the uncalibrated `$125/kW-yr` fleet service formula queued under `MAJ-05` (without modifying `Q0` or the service formula). |
| **`MIN-06`** | **FIXED** | Relabeled `BLOOM_HR_HHV = 6415.0` in `bloom_phase1_model.py` and Table 3A as `"Mean-efficiency equivalent (59% LHV / 53.2% HHV; harmonic mean of 5,811–7,127 Btu/kWh; arithmetic midpoint = 6,469)"`. |
| **`MIN-07`** | **FIXED** | Fixed Table 3B `CCGT — Med` Low LR 2035 spread to `+$1,217` (noting exact Med CCGT midpoint `$1,585.5/kW`) and tightened Section 4 bullet 4 constant-price (`$3,750/kW`) range to `$95–$98/MWh` Avg LR (`$94.5–$97.8/MWh`; `$92.6–$99.3/MWh` across all LR cases after Year 15 stack salvage credit, vs. `$93.5–$99.3/MWh` pre-salvage). |
| **`MIN-08`** | **FIXED** | Updated Market Snapshot callout with exact Dec 28 quote context (`$214.14` quote; late-Dec close `$212.42`, intraday `$211.35–$220.74`) and exact Sep 30, 2026 Q3 10-Q debt/lease split (`$2,782.0M` total = `$2,473.5M` long-term recourse convertible notes, `$3.0M` current non-recourse debt, `$185.0M` financing obligations, `$120.5M` operating leases), flagging if-converted dilution vs. debt treatment for Phase 2 EV modeling. |
| **`MIN-09`** | **FIXED** | Verified exact EIA/Sargent & Lundy Jan 2024 **Case 6** (`627 MW` 1×1×1 H-Class Single-Shaft CCGT) O&M (`$15.51/kW-yr` FOM, `$3.33/MWh` VOM), updated `COMPETITORS["CCGT"]` in `bloom_phase1_model.py`, and synced Tables 3A/3C/3D/3E (CCGT LCOE `+$0.2–$0.3/MWh` to `$43.7 / $51.2 / $58.7/MWh`). |
| **`MIN-10`** | **FIXED** | Eliminated stranded Year 12 / Year 14 stack-swap distortion in `bloom_tco()` by crediting linear unamortized residual value of any final partial-life stack at Year 15 (`residual_frac = (t + stack_life - 15) / stack_life`, discounted from Year 15 at 8% WACC). Updated Tables 3C/3D/3E & Section 4 (2035 Bloom LCOE improves to `$74.2/MWh` Avg LR and `$67.7/MWh` High LR; High LR parity pulls forward to **2031** vs. Aero Low and **2035** vs. RICE Low) and documented the salvage-credit adjustment in Sections 3A & 3C. |
| **`MIN-11`** | **FIXED** | Standardized FY2018 source citation identically across CSV and Report Table 1A (`Filing: BE FY2018/FY2020 10-K, Restated`) and clarified in Section 2A that Nebius's `$2.6B / 328 MW` headline figure reflects total multi-year product + service contract value, not standalone equipment ASP. |

### Automated Verification & Major-Issue Boundary Check
- **Cross-File Verification:** Re-ran `bloom_phase1_model.py` and executed an automated Python cross-check verifying **0 discrepancies** across `bloom_phase1_model.py`, all 5 CSV files (`historical_financials.csv`, `bloom_2035_scenarios.csv`, `competitor_capex_3x3.csv`, `competitor_tco_3x3.csv`, `gas_sensitivity.csv`), and every table in `bloom_energy_phase1_valuation.md`, plus **0 unescaped literal `$` characters** in prose/tables.
- **Major Issues Boundary (`MAJ-01`–`MAJ-07`) Confirmed Untouched:** Q3 2026 `38.4%`/`21.4%` & `C0 = $2,002/kW` (`MAJ-01`), Section 48E ITC omission (`MAJ-02`), 2019$/2023$ RICE/Aero CapEx/O&M/heat rates (`MAJ-03`), `$3,250/kW` ASP & `Q0 = 3.31 GW` (`MAJ-04`), `$125/kW-yr` P&L vs. TCO Service structure (`MAJ-05`), Section 2C Constant-ASP P&L (`MAJ-06`), and `$500/kW` installation / BESS / N+1 assumptions (`MAJ-07`) remain unchanged awaiting user review.


---

## Section 6: Major Issues Resolution Log (v2.0 — Option A Implemented Across All 7)

Per user approval (*"go with option A on all 7"*), all seven major structural issues (`MAJ-01`–`MAJ-07`) were implemented in `bloom_phase1_model.py` (v2.0), regenerated across 7 CSV datasets, and synced into `bloom_energy_phase1_valuation.md`:

- **`MAJ-01` (Resolved — Pure GAAP Baseline):** Replaced Q3 2026 Non-GAAP margins (`38.4%` Prod / `21.4%` Svc) with exact audited Q3 2026 10-Q GAAP disaggregated Cost of Revenue (`$666,978k` Prod → **37.9%** GM; `$55,508k` Svc → **+17.8%** GM; `$88,954k` Inst; `$7,293k` Elec; sum `$818,733k`). Anchored `C0` and all 2026–2035 margins strictly on GAAP.
- **`MAJ-02` (Resolved — Dual Unsubsidized + US Post-Section 48E ITC TCO):** Added statutory OBBBA (July 2025) IRC §48E fuel cell ITC schedule (`25.0%` net effective 2026–2033, `18.75%` in 2034, `12.5%` in 2035, `0.0%` in 2036+) across Tables 3B, 3C, 3D, 3E, 3F, and 3G alongside the unsubsidized benchmark, explicitly quantifying the 2034–2036 `+$8.5/MWh` ITC cliff.
- **`MAJ-03` (Resolved — Uniform 2026 Real USD & Baseload 90% CF LTSAs):** Re-indexed EIA Jan 2024 2023$ Low CapEx (+10% inflation; +10% IDC on CCGT) and EIA Feb 2020 2019$ RICE O&M (+27% inflation) to 2026 Real USD; set RICE practical heat rate to `8,100 Btu/kWh HHV`; applied realistic 90% CF baseload Aeroderivative LTSA O&M (`$30/kW-yr` FOM, `$14/MWh` VOM); corrected all primary citations.
- **`MAJ-04` (Resolved — FY25 10-K `~1.5 GW` Reconciliation & Starting ASP Sensitivity):** Reconciled `1.50 GW` active fleet (FY25 10-K) vs. `2.01 GW` gross cumulative manufactured (`Q0 = 3.15 GW` end-2026); anchored base 2026 ASP conservatively to `$3,450/kW` (`C0 = $2,143/kW` GAAP; FY26E rev `$4.47B` squarely inside `$4.4B–$4.6B` guidance; realized 2018→26 GAAP LR = `14.6%`); added Section 3G (`asp_sensitivity.csv`) testing `$3,250`, `$3,450`, and `$3,636/kW`.
- **`MAJ-05` (Resolved — Unified Service Sub-Model):** Removed contradictory `$280–$300/kW-yr` check; unified new 2026+ cohort service fees between Bloom's P&L and Section 3C Customer TCO (`$45/kW-yr` non-stack FOM + PV-annualized stack swaps capped at **28.0% steady-state GAAP Service GM**), eliminating `>$1B/yr` double-counting.
- **`MAJ-06` (Resolved — TCO-Consistent Primary P&L):** Replaced Section 2C's Constant-ASP headline with TCO-consistent **35% GAAP Product GM** (`20.1%` 2035 Avg LR OM, `$2.77B` OpInc) and **50/50 Savings Pass-Through** (`39.5%` OM, `$7.60B` OpInc), relegating Constant-ASP (`44.6%` OM) to an explicit zero-price-erosion ceiling memo column.
- **`MAJ-07` (Resolved — `$750/kW` Turnkey EPC & Islanded AI Campus TCO):** Raised Bloom turnkey BTM EPC from `$500` to **`$750/kW`** across all matrices and added Section 3F (`islanded_ai_tco.csv`) applying symmetric islanded prime-power adjustments (`+$150/kW` BESS + `+5%` N+1 on Bloom vs. `+15%` N+1 on Aero GT and `+10%` N+1 on RICE).
