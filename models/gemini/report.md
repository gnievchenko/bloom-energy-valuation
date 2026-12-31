# Bloom Energy (`NYSE: BE`) — Phase 1 Valuation Analysis (v3.1, Pure Generator-vs-Generator)

> [!NOTE]
> **Scope & Audit Status (v3.1)**: Pure **generator-vs-generator** comparison (BESS and grid bands stripped out) on a standardized **15-year commercial PPA tenor & 10% WACC** across Bloom SOFC, On-Site OCGT (Aero), On-Site CCGT (100–250 MW), and On-Site Reciprocating Engines (ICE), calibrated to BloombergNEF’s generator-only LCOEs (Total minus BESS at \$3.50 gas: ICE `~\$94`, OCGT `~\$97`, On-Site CCGT `~\$100`, Fuel Cell `~\$132/MWh`). Incorporates pure GAAP Q3 2026 baseline, actual 2026 `\$3,450/kW` ASP (`37.9%` GM), BNEF-aligned `\$1,750/kW` Bloom site BoP+Dev, and Section 48E ITC strictly on Bloom Fuel Cell + BoP (`25%` net 2026–2033 → `18.75%` '34 → `12.5%` '35 → `0%` '36+). Reproducible via [bloom_phase1_model.py](model.py) | Dashboard: [bloom_phase1_dashboard.html](charts/index.html).
> **Market Snapshot (Dec 28, 2026)**: Share price **\$214.14** quote (late-Dec close \$212.42, intraday \$211.35–\$220.74; 52w range \$84.14–\$351.28) `[Market: Yahoo Finance]`; Basic shares **295.7M** as of Oct 19, 2026, Diluted Q3 weighted-avg **324.3M** `[Filing: BE Q3 2026 10-Q]`; Cash & equiv. **\$2,486.7M** vs. Total Debt & Lease Liabilities **\$2,782.0M** (**\$2,473.5M** long-term recourse convertible notes, **\$3.0M** current non-recourse debt, **\$185.0M** financing obligations, **\$120.5M** operating lease liabilities — Phase 2 will apply if-converted dilution vs. debt cleanly to avoid double-counting against 324.3M diluted shares) as of Sep 30, 2026 `[Filing: BE Q3 2026 10-Q]`.

---

## 1. Historical Reconstruction (FY2018 → Q3 2026, Pure GAAP)

### 1A. Audited GAAP Segment Revenue, Gross Profit & Overheads (`\$M`)

| Period | Total Rev | Product Rev | Install Rev | Service Rev | Elec Rev | Total GP (GM%) | Prod GM% | Svc GM% | R&D | S&M | G&A | Total OpEx (% Rev) | OpInc (OM%) | Source / Basis |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **FY2018** | \$632.6 | \$401.3 | \$68.3 | \$83.4 | \$79.7 | \$105.8 (16.7%) | 29.9% | -20.8% | \$89.1 | \$62.8 | \$118.8 | \$270.8 (42.8%) | -\$165.0 (-26.1%) | `[Filing: BE FY2018/FY2020 10-K, Restated]` |
| **FY2019** | \$785.2 | \$556.6 | \$61.2 | \$95.8 | \$71.6 | \$97.6 (12.4%) | 21.8% | -4.6% | \$104.2 | \$73.6 | \$152.7 | \$330.4 (42.1%) | -\$232.8 (-29.6%) | `[Filing: BE FY2020 10-K, Restated]` |
| **FY2020** | \$794.2 | \$518.6 | \$101.9 | \$109.6 | \$64.1 | \$165.8 (20.9%) | 35.8% | -20.7% | \$83.6 | \$55.9 | \$107.1 | \$246.6 (31.0%) | -\$80.8 (-10.2%) | `[Filing: BE FY2020 10-K]` |
| **FY2021** | \$972.2 | \$663.5 | \$96.1 | \$144.2 | \$68.4 | \$197.6 (20.3%) | 28.9% | -2.8% | \$103.4 | \$86.5 | \$122.2 | \$312.1 (32.1%) | -\$114.5 (-11.8%) | `[Filing: BE FY2022/FY2023 10-K]` |
| **FY2022** | \$1,199.1 | \$880.7 | \$92.1 | \$151.0 | \$75.4 | \$148.3 (12.4%) | 30.0% | -11.6% | \$150.6 | \$90.9 | \$167.7 | \$409.3 (34.1%) | -\$261.0 (-21.8%) | `[Filing: BE FY2023 10-K]` |
| **FY2023** | \$1,333.5 | \$975.2 | \$92.8 | \$183.1 | \$82.4 | \$197.8 (14.8%) | 35.4% | -20.7% | \$155.9 | \$90.0 | \$160.9 | \$406.7 (30.5%) | -\$208.9 (-15.7%) | `[Filing: BE FY2023/FY2025 10-K]` |
| **FY2024** | \$1,473.9 | \$1,085.2 | \$122.3 | \$213.5 | \$52.8 | \$404.6 (27.5%) | 36.8% | -0.7% | \$148.6 | \$68.0 | \$165.1 | \$381.7 (25.9%) | +\$22.9 (+1.6%) | `[Filing: BE FY2024/FY2025 10-K]` |
| **FY2025** | \$2,024.0 | \$1,531.3 | \$204.1 | \$228.3 | \$60.4 | \$587.4 (29.0%) | 35.2% | +10.0% | \$186.0 | \$130.2 | \$198.4 | \$514.6 (25.4%) | +\$72.8 (+3.6%) | `[Filing: BE FY2025 10-K]` |
| **9M 2026** | \$3,052.3 | \$2,662.4 | \$161.8 | \$198.5 | \$29.7 | \$998.2 (32.7%) | **36.5%** | **+16.7%** | \$179.9 | \$133.9 | \$204.6 | \$518.3 (17.0%) | +\$479.9 (+15.7%) | `[Filing: BE Q3 2026 10-Q, GAAP]` |
| **Q3 2026** | \$1,235.8 | \$1,073.6 | \$84.9 | \$67.6 | \$9.8 | \$417.1 (33.8%) | **37.9%** | **+17.8%** | \$64.1 | \$52.4 | \$75.1 | \$191.7 (15.5%) | +\$225.4 (+18.2%) | `[Filing: BE Q3 2026 10-Q, GAAP]` |

* **GAAP vs. Non-GAAP Bridge (Q3 2026)**: Exact Q3 2026 10-Q GAAP Cost of Revenue lines are Product \$667.0M (**37.9%** GM), Installation \$89.0M (-4.8% GM), Service \$55.5M (**+17.8%** GM), and Electricity \$7.3M (+25.7% GM), summing to \$818.7M exact `[Filing: BE Q3 2026 10-Q]`. Non-GAAP Q3 margins reported in the earnings release were **38.4%** Product GM, **21.4%** Service GM, **34.5%** Total GM, and **23.1%** Non-GAAP Operating Margin (\$285.7M), reflecting ~\$9.0M COGS SBC and ~\$51.3M OpEx SBC `[Mgmt: Q3 2026 Earnings Release]`.
* **SBC & Cash Flow Inflection**: Total 9M 2026 SBC was **\$173.5M** (5.7% of revenue, +72.6% YoY vs. \$100.5M in 9M 2025) `[Filing: BE Q3 2026 10-Q]`. Operating cash flow inflected from **-\$69.5M** (FY23) → **+\$92.0M** (FY24) → **+\$418.1M** (FY25) `[Filing: BE FY2025 10-K]`. FY2026 revenue guidance stands at **\$4.4B–\$4.6B** (\$4.5B midpoint) `[Mgmt: Q3 2026 Release]`.

---

### 1B. Historical Unit Economics: Product ASP, GAAP COGS & Stack vs. BoP Split (`\$/kW`)

> [!IMPORTANT]
> **Post-2023 Disclosure Gap & Cumulative GW Reconciliation (`MAJ-04`)**: Bloom discontinued reporting `Product accepted (100 kW equivalents)` and `Product costs of product accepted (per kW)` in the FY2024 10-K `[Filing: BE FY2024 10-K]`. Because FY2023 audited ASP was **\$3,636/kW** while regulatory/utility benchmarks cite **\$3,200–\$3,400/kW**, our v2.0 base case uses a conservative post-2023 ASP glidepath (**\$3,550** FY24 → **\$3,500** FY25 → **\$3,450/kW** 2026E) and provides an explicit **\$3,250 vs. \$3,450 vs. \$3,636/kW Starting-ASP Sensitivity** in Section 3G.
> **Gross Cumulative Manufactured vs. Active Fleet**: Pre-2018 gross cumulative deployments (~0.25 GW) + audited FY2018–FY2023 acceptances (1.02 GW) + implied FY2024–FY2025 shipments (0.74 GW) = **2.01 GW gross cumulative manufactured** by end-2025 (used for Wright’s Law learning experience), reconciling with Bloom’s **FY2025 10-K disclosure of ~1.5 GW active deployed fleet** after ~0.5 GW of early-generation retirements and legacy PPA turnovers `[Filing: BE FY2025 10-K; Derived]`.
> **Stack vs. BoP Split**: Total Product COGS (`\$/kW`) is anchored directly to audited GAAP `Cost of product revenue` and split **28%–33% SOFC Stack (Hot Box repeat units) / 67%–72% BoP & factory overhead**, grounded in DOE/NETL/Strategic Analysis stationary natural-gas SOFC manufacturing models (**25%–29% Stack / 71%–75% BoP** at commercial scale) `[Lit: DOE/NETL/Strategic Analysis SOFC Models]`.

| Period | MW Accepted / Est. | Gross Cum. GW | Product ASP (\$/kW) | GAAP Prod COGS (\$/kW) | Mgmt Unit Cost (\$/kW) | Est. Stack COGS (\$/kW) | Est. BoP COGS (\$/kW) | OpEx (\$/kW) | Provenance & Basis |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **FY2018** | 80.9 MW | 0.33 GW | \$4,961 | \$3,477 | \$3,372 | \$1,147 *(33%)* | \$2,329 *(67%)* | \$3,347 | `[Filing: 809 units; FY20 10-K Item 7; Lit: Stack%]` |
| **FY2019** | 119.4 MW | 0.45 GW | \$4,662 | \$3,647 | \$2,881 | \$1,167 *(32%)* | \$2,480 *(68%)* | \$2,767 | `[Filing: 1,194 units; FY20 10-K]` |
| **FY2020** | 132.6 MW | 0.58 GW | \$3,911 | \$2,509 | \$2,368 | \$778 *(31%)* | \$1,731 *(69%)* | \$1,860 | `[Filing: 1,326 units; FY20 10-K]` |
| **FY2021** | 187.9 MW | 0.77 GW | \$3,531 | \$2,510 | \$2,351 | \$778 *(31%)* | \$1,732 *(69%)* | \$1,661 | `[Filing: 1,879 units; FY22/23 10-K]` |
| **FY2022** | 228.1 MW | 1.00 GW | \$3,861 | \$2,701 | \$2,453 | \$810 *(30%)* | \$1,891 *(70%)* | \$1,794 | `[Filing: 2,281 units; FY23 10-K]` |
| **FY2023** | 268.2 MW | 1.27 GW | \$3,636 | \$2,349 | \$2,108 | \$705 *(30%)* | \$1,645 *(70%)* | \$1,516 | `[Filing: 2,682 units; FY23 10-K]` |
| **FY2024** | *~306 MW* | *1.57 GW* | *\$3,550* | *\$2,244* | *Discont.* | *\$651 (29%)* | *\$1,593 (71%)* | *\$1,249* | `[Filing: Rev/COGS; Est: $3,550/kW ASP]` |
| **FY2025** | *~438 MW* | *2.01 GW* | *\$3,500* | *\$2,269* | *Discont.* | *\$647 (28.5%)* | *\$1,623 (71.5%)* | *\$1,176* | `[Filing: Rev/COGS; Est: $3,500/kW ASP]` |
| **9M 2026** | *~772 MW* | *2.78 GW* | *\$3,450* | *\$2,190* | *Discont.* | *\$613 (28%)* | *\$1,577 (72%)* | *\$672* | `[Filing: Q3 26 10-Q GAAP; Est: $3,450/kW ASP]` |
| **Q3 2026** | *~311 MW* | *2.78 GW* | *\$3,450* | *\$2,143* | *Discont.* | *\$600 (28%)* | *\$1,543 (72%)* | *\$616* | `[Filing: Q3 26 10-Q GAAP 37.9% GM; Est: $3,450/kW]` |

*Note: The gap between GAAP Product COGS/kW and Mgmt Unit Cost/kW (\$105–\$766/kW in FY2018–FY2023) reflects period manufacturing overhead, warranty accruals, excess/obsolete inventory charges, and unabsorbed factory depreciation `[Filing: BE 10-K Item 7]`.*

### 1C. Structural Takeaways on Margin & Overhead Evolution
1. **Verified Realized Learning Rate**: Across FY2018–FY2023 (**1.94 cumulative doublings**), Bloom achieved an **18.3% realized learning rate** on GAAP Product COGS/kW (\$3,477 → \$2,349/kW) and **21.5%** on management's pure unit cost accepted (\$3,372 → \$2,108/kW) `[Derived from Filing data]`. Extending through Q3 2026 at conservative \$3,450/kW ASP (**3.07 doublings**, \$3,477 → \$2,143/kW GAAP) yields a **14.6% realized GAAP learning rate**—squarely inside empirical SOFC literature (**14%–19%**) `[Lit: Schoots et al. / Schmidt et al., Nature Energy / OSTI]`.
2. **Operating Overhead Leverage**: OpEx per kW shipped fell **82%** from **\$3,347/kW** (42.8% of revenue) in FY2018 to **\$616/kW** (15.5% of revenue) in Q3 2026 `[Derived from Filing data]`.
3. **True GAAP Service Margin Inflection**: Audited GAAP Service GM improved from **-20.7%** (FY23) → **-0.7%** (FY24) → **+10.0%** (FY25) → **+16.7%** (9M 2026) → **+17.8%** (Q3 2026) as stack life matured to ~5 years and hot-box unit costs dropped `[Filing: BE FY2025 10-K & Q3 2026 10-Q]`.

---

## 2. Simple Financial Model & Wright’s Law COGS Extrapolation (2026–2035)

### 2A. Backlog, Capacity Anchor & Unified Service Sub-Model
* **Order Backlog**: Entered 2026 with **~\$6B Product Backlog** (~2.5× YoY, ~1.74 GW at \$3,450/kW) and **>\$20B Total Backlog** including 5–20 year service agreements `[Mgmt: FY2025/Q1 2026 Disclosures]`. Anchored by **Oracle** (up to 2.8 GW master framework, ~1.2 GW initial blocks), **AEP** (up to 1 GW framework, 100 MW initial), **Nebius** (328 MW; \$2.6B headline value is total multi-year product + service contract value, not equipment-only ASP), and a **\$25B Brookfield AI Infrastructure financing framework** (expanded from \$5B) `[Mgmt/Press: 2025–2026 SEC 8-Ks & Releases]`.
* **Capacity & Baseline Volume Path (Pre-Market-Share Call)**: Scaling from **1 GW → 2 GW** annual capacity by end-2026, tracking toward **3+ GW** in 2027–2028, with existing footprint scalable to **5 GW/yr** `[Mgmt: Q3 2026 Call]`. Baseline annual deployments: **1.14 GW** (FY26E, landing directly on **\$4.47B** revenue inside \$4.4B–\$4.6B guidance) → **1.80 GW** (2027) → **2.40 GW** (2028) → **3.00 GW** (2029) → **3.50 GW** (2030) → **5.00 GW/yr** by 2035 (**36.20 GW gross cumulative** = **3.52 doublings** from end-2026's **3.15 GW** $Q_0$) `[Assumption: capacity-anchored baseline; replaced by your TAM/share call in Phase 2]`.
* **Unified Service Sub-Model (`MAJ-05` Fix)**: Eliminates P&L-vs-TCO double-counting. Legacy pre-2026 partner-diluted active fleet (**1.50 GW** per FY25 10-K) earns **\$125/kW-yr**; all 2026+ full-scope cohorts pay the **exact same annualized customer service fee** in both Bloom's P&L and Section 3C Customer TCO (`\$45/kW-yr` non-stack FOM + PV-annualized stack swaps priced at a **capped 28.0% steady-state GAAP Service GM**, ramping from Q3 2026's audited 17.8% GAAP by 2028) `[Derived/Assumption]`.

### 2B. Wright’s Law Learning Rate Scenarios (Split Stack vs. BoP, Pure GAAP)

Anchored to end-2026 cumulative manufactured $Q_0 = 3.15$ GW, Stack $C_0$ = **\$600/kW**, BoP $C_0$ = **\$1,543/kW**, Total GAAP $C_0$ = **\$2,143/kW**:
$$C(Q) = C_{\text{Stack},0}\left(\frac{Q}{Q_0}\right)^{-b_{\text{Stack}}} + C_{\text{BoP},0}\left(\frac{Q}{Q_0}\right)^{-b_{\text{BoP}}}, \quad b = -\frac{\ln(1 - LR)}{\ln(2)}$$

| Scenario | Stack LR | BoP LR | Implied Blended LR (2026→2035) | Stack Life (2026 / 2030 / 2035) | Source / Rationale |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Low LR (Bear)** | **14%** | **6%** | **8.1%** | 5 / 5 / 5 yrs | `[Lit: Schoots/Schmidt SOFC lower bound 14% stack; Assumption: mature industrial BoP floor 6%]` |
| **Average LR (Base)** | **20%** | **11%** | **13.3%** | 5 / 6 / 6 yrs | `[Lit/Derived: Commercial SOFC scaling; slightly below Bloom's 14.6% realized 2018–26 GAAP pace per IEA curve-flattening]` |
| **High LR (Bull)** | **26%** | **15%** | **17.7%** | 5 / 6 / 7 yrs | `[Lit/Derived: Matches Bloom's 2018–23 18.3% GAAP pace sustained via automation & DOE/NETL high-volume targets]` |

### 2C. Projected COGS (`\$/kW`) & TCO-Consistent GAAP P&L Bridge (`MAJ-06` Fix)

*Primary P&L shows **Target 35% GAAP Product GM + Unified 28% Cap Service GM** (exact pricing required for Section 3D TCO parity), paired with **50/50 Savings Pass-Through** (50% of COGS savings passed to ASP, 50% kept as margin) and a **Constant Backlog ASP (`\$3,450/kW`) Ceiling Memo**. Turnkey BTM installation = **\$750/kW** (`MAJ-07`). OpEx scales semi-variably (`\$505M × 1.05^(t-2026) + 6% × Revenue`, matching 9M26's 17.0% run-rate).*

| Scenario & Year | Gross Cum. GW | Stack / BoP / Total COGS (\$/kW) | 35% GM Inst. Price (\$/kW)* | Unified Svc GM% (Cohort Fee) | **35% GM Rev (\$M)** | **35% GM Blended GM%** | **35% GM OpEx (% Rev)** | **35% GM GAAP OpInc (OM%)** | **50/50 Pass-Thru OpInc (OM%)** | *Memo: Const-ASP OpInc (OM%)* |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2026E Anchor (Avg LR)** | **3.15** | **\$600 / \$1,543 / \$2,143** | **\$4,047** | **17.8%** *(\$113.8)* | **\$4,469** | **34.7%** | **17.3%** | **\$775 (17.4%)** | **\$775 (17.4%)** | *\$775 (17.4%)* |
| **Low LR — 2028** | 7.35 | \$499 / \$1,431 / \$1,930 | \$3,719 | 27.3% *(\$122.4)* | \$8,312 | 32.5% | 12.7% | \$1,645 (19.8%) | \$2,486 (26.8%) | *\$2,726 (28.6%)* |
| **Low LR — 2030** | 13.85 | \$435 / \$1,352 / \$1,787 | \$3,499 | 28.0% *(\$118.7)* | \$11,679 | 32.4% | 11.3% | \$2,465 (21.1%) | \$4,178 (30.7%) | *\$4,762 (33.3%)* |
| **Low LR — 2032** | 21.95 | \$393 / \$1,298 / \$1,691 | \$3,352 | 28.0% *(\$116.0)* | \$13,973 | 32.1% | 10.8% | \$2,975 (21.3%) | \$5,422 (32.4%) | *\$6,312 (35.5%)* |
| **Low LR — 2035** | **36.20** | **\$353 / \$1,241 / \$1,594** | **\$3,202** | **28.0%** *(\$112.8)* | **\$16,972** | **31.8%** | **10.6%** | **\$3,598 (21.2%)** | **\$6,984 (33.6%)** | *\$8,271 (37.1%)* |
| **Avg LR — 2028** | 7.35 | \$457 / \$1,338 / \$1,795 | \$3,512 | 28.0% *(\$107.9)* | \$7,725 | 32.6% | 13.2% | \$1,494 (19.3%) | \$2,650 (29.3%) | *\$3,041 (32.1%)* |
| **Avg LR — 2030** | 13.85 | \$373 / \$1,203 / \$1,576 | \$3,174 | 28.0% *(\$88.8)* | \$10,298 | 32.4% | 12.0% | \$2,101 (20.4%) | \$4,533 (34.7%) | *\$5,463 (38.7%)* |
| **Avg LR — 2032** | 21.95 | \$321 / \$1,113 / \$1,435 | \$2,957 | 28.0% *(\$86.7)* | \$11,812 | 32.2% | 11.7% | \$2,413 (20.4%) | \$5,907 (37.4%) | *\$7,300 (42.1%)* |
| **Avg LR — 2035** | **36.20** | **\$273 / \$1,024 / \$1,297** | **\$2,746** | **28.0%** *(\$84.2)* | **\$13,746** | **31.8%** | **11.7%** | **\$2,769 (20.1%)** | **\$7,597 (39.5%)** | *\$9,578 (44.6%)* |
| **High LR — 2028** | 7.35 | \$415 / \$1,265 / \$1,680 | \$3,335 | 28.0% *(\$95.9)* | \$7,226 | 32.6% | 13.7% | \$1,362 (18.9%) | \$2,785 (31.5%) | *\$3,305 (35.1%)* |
| **High LR — 2030** | 13.85 | \$315 / \$1,091 / \$1,406 | \$2,913 | 28.0% *(\$79.6)* | \$9,211 | 32.4% | 12.7% | \$1,814 (19.7%) | \$4,823 (38.2%) | *\$6,032 (43.1%)* |
| **High LR — 2032** | 21.95 | \$258 / \$979 / \$1,237 | \$2,653 | 28.0% *(\$77.4)* | \$10,269 | 32.1% | 12.6% | \$2,006 (19.5%) | \$6,307 (41.6%) | *\$8,088 (47.1%)* |
| **High LR — 2035** | **36.20** | **\$208 / \$871 / \$1,078** | **\$2,409** | **28.0%** *(\$67.5)* | **\$11,624** | **31.8%** | **12.7%** | **\$2,213 (19.0%)** | **\$8,105 (44.3%)** | *\$10,598 (50.1%)* |

*\*`35% GM Inst. Price` = `Total Prod COGS / 0.65 + \$750/kW EPC`. Notice that under fixed 5 GW volume and pure cost-plus 35% GM pricing, Low LR shows higher revenue/OpInc only because volume is held fixed before Phase 2; in Phase 2, High LR's vastly lower LCOE (`\$73.1` vs. `\$90.6/MWh`) drives far higher market share and/or margin retention (see 50/50 column where High LR beats Low LR OpInc by +\$1.1B!). Full annual series in [bloom_2035_scenarios.csv](data/extended/bloom_2035_scenarios.csv).*

---

## 3. Pure Generator-vs-Generator CapEx (`\$/kW`) & TCO Benchmarking (v3.1, 2026–2035)

### 3A. Standardized Generator Parameters (15-Yr PPA Tenor, 10% WACC, 90% CF, No BESS, 2026 Real USD)

All four generators share an identical **15-year commercial PPA tenor at 10.0% WACC** ($\text{CRF} = 0.1315 \rightarrow \$16.68/\text{MWh}$ per $\$1,000/\text{kW}$ CapEx), excluding BESS completely. Bloom 2026 starts at actual `\$3,450/kW` backlog ASP (`37.9%` GAAP GM) and transitions to `35%` Product GM from 2027 onward, with BNEF-aligned `\$1,350/kW` site BoP/EPC + `\$400/kW` development (`\$1,750/kW` non-equipment CapEx).

| Parameter | Bloom Energy (SOFC) | On-Site OCGT (Aero GT) | On-Site Engine (ICE) | On-Site CCGT (100–250 MW) | Inline Source / Basis |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Base EPC CapEx — Low / Med / High** | *Wright's Law + \$1,350 BoP* | \$1,767 / \$2,084 / \$2,400 | \$2,145 / \$2,322 / \$2,500 | \$2,350 / \$2,850 / \$3,350 | `[Lit/Derived: EIA Jan 24/Feb 20 inflated to 2026$; GridLab/EFG 2025; BNEF on-site generator CapEx]` |
| **N+1 & Dev Layer (No BESS)** | +5% N+1 · \$400 Dev | +15% N+1 · \$350 Dev | +10% N+1 · \$300 Dev | +10% N+1 · \$400 Dev | `[Lit/Derived: BNEF generator dev bars ($6–$11/MWh) & modular vs. turbine N+1]` |
| **Generator CapEx — Low / Med / High** | *\$5,440 (2026) → \$3,914 (2035 Avg)* | **\$2,382 / \$2,746 / \$3,110** | **\$2,660 / \$2,855 / \$3,050** | **\$2,985 / \$3,535 / \$4,085** | `[Derived: Base × (1 + N+1) + Dev]` |
| **Net Heat Rate (HHV)** | **6,415 Btu/kWh** *(53.2% HHV)* | **9,447 Btu/kWh** *(36.1% HHV)* | **8,100 Btu/kWh** *(42.1% HHV)* | **7,000 Btu/kWh** *(48.7% HHV)* | `[Lit/OEM: Bloom Spec; EIA Jan 24 Case 3; EIA/OEM ICE; BNEF small on-site CCGT ~7,000 HHV]` |
| **Baseload FOM / VOM (2026\$)** | **\$45/kW-yr** + swaps @ 28% GM | **\$30.00 / \$14.00/MWh** | **\$44.65 / \$7.23/MWh** | **\$25.00 / \$4.50/MWh** | `[Lit/Derived: 90% CF Aero LTSA; EIA Feb 2020 RICE × 1.27; small on-site CCGT O&M]` |
| **US Section 48E ITC (`OBBBA, July 2025`)** | **25% net** ('26–'33) → **18.75%** ('34) → **12.5%** ('35) → **0%** ('36+) | **0%** | **0%** | **0%** | `[Law: IRC §48E applies strictly to Bloom fuel cell + BoP]` |

---

### 3B. Dual 3 × 3 Generator-Only TCO Crossover Matrix (`\$4.50/MMBtu` Base Gas, No BESS)

*2026 Calibration Check at \$3.50 Gas (High, Unsub): ICE **\$92.7** (BNEF ~\$94.1) · On-Site CCGT **\$100.6** (BNEF ~\$99.5) · OCGT **\$103.3** (BNEF ~\$97.0) · Bloom Unsub **\$127.9** (BNEF ~\$131.8) · Bloom w/ US §48E **\$105.2/MWh** (still above ICE, On-Site CCGT, and High OCGT in 2026).*

| On-Site Generator & Regime (LCOE) | Bloom Low LR (Unsub '35 \$116.6 \| 48E '33 \$99.8) | Bloom Avg LR (Unsub '35 \$105.0 \| 48E '33 \$90.6) | Bloom High LR (Unsub '35 \$97.0 \| 48E '33 \$85.3) |
| :--- | :--- | :--- | :--- |
| **On-Site Engine (ICE) — Low (\$94.3)** | Unsub: **>2035** (+\$22.4) \| **US 48E: >2035** | Unsub: **>2035** (+\$10.8) \| **US 48E: 2031** | Unsub: **>2035** (+\$2.8) \| **US 48E: 2030** |
| **On-Site Engine (ICE) — Med (\$97.5)** | Unsub: **>2035** (+\$19.1) \| **US 48E: >2035** | Unsub: **>2035** (+\$7.5) \| **US 48E: 2030** | Unsub: **2035** (-\$0.5) \| **US 48E: 2029** |
| **On-Site Engine (ICE) — High (\$100.8)** | Unsub: **>2035** (+\$15.9) \| **US 48E: 2032** | Unsub: **>2035** (+\$4.3) \| **US 48E: 2029** | Unsub: **2034** (-\$3.7) \| **US 48E: 2028** |
| **On-Site OCGT (Aero) — Low (\$100.6)** | Unsub: **>2035** (+\$16.0) \| **US 48E: 2033** | Unsub: **>2035** (+\$4.4) \| **US 48E: 2029** | Unsub: **2034** (-\$3.6) \| **US 48E: 2028** |
| **On-Site OCGT (Aero) — Med (\$106.7)** | Unsub: **>2035** (+\$10.0) \| **US 48E: 2028** | Unsub: **2034** (-\$1.6) \| **US 48E: 2027** | Unsub: **2031** (-\$9.7) \| **US 48E: 2027** |
| **On-Site OCGT (Aero) — High (\$112.7)** | Unsub: **>2035** (+\$3.9) \| **US 48E: 2027** | Unsub: **2031** (-\$7.7) \| **US 48E: 2026** | Unsub: **2029** (-\$15.7) \| **US 48E: 2026** |
| **On-Site CCGT — Low (\$89.3)** | Unsub: **>2035** (+\$27.4) \| **US 48E: >2035** | Unsub: **>2035** (+\$15.8) \| **US 48E: >2035** | Unsub: **>2035** (+\$7.8) \| **US 48E: 2031** |
| **On-Site CCGT — Med (\$98.4)** | Unsub: **>2035** (+\$18.2) \| **US 48E: >2035** | Unsub: **>2035** (+\$6.6) \| **US 48E: 2030** | Unsub: **2035** (-\$1.4) \| **US 48E: 2028** |
| **On-Site CCGT — High (\$107.6)** | Unsub: **>2035** (+\$9.0) \| **US 48E: 2028** | Unsub: **2033** (-\$2.6) \| **US 48E: 2027** | Unsub: **2030** (-\$10.6) \| **US 48E: 2027** |

---

### 3C. Natural Gas Price Sensitivity (`\$/MWh`, Avg LR Bloom vs. Medium Generators, No BESS)

| Delivered Gas Price (HHV) | Bloom Unsub (26 / 30 / 35) | Bloom US 48E (26 / 30) | ICE Med | OCGT Med | On-Site CCGT Med | Unsub '35 Δ vs. ICE / OCGT / CCGT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **\$3.00 / MMBtu** *(Shale Basin)* | \$124.6 / \$103.5 / \$95.4 | \$102.0 / \$85.3 | \$85.4 | \$92.5 | \$87.9 | +\$10.0 / +\$2.9 / +\$7.5 |
| **\$3.50 / MMBtu** *(BNEF Calibration)* | \$127.9 / \$106.7 / \$98.6 | \$105.2 / \$88.5 | \$89.4 | \$97.2 | \$91.4 | +\$9.2 / +\$1.4 / +\$7.2 |
| **\$4.50 / MMBtu** *(Base US)* | \$134.3 / \$113.1 / \$105.0 | \$111.6 / \$94.9 | \$97.5 | \$106.7 | \$98.4 | +\$7.5 / **-\$1.6** / +\$6.6 |
| **\$5.00 / MMBtu** *(Moderate Firm)* | \$137.5 / \$116.3 / \$108.2 | \$114.8 / \$98.1 | \$101.6 | \$111.4 | \$101.9 | +\$6.6 / **-\$3.2** / +\$6.3 |
| **\$8.00 / MMBtu** *(EU, Asia, CA/NE)* | \$156.7 / \$135.6 / \$127.5 | \$134.0 / \$117.4 | \$125.9 | \$139.7 | \$122.9 | +\$1.6 / **-\$12.2** / +\$4.6 |

---

## 4. Key Insights & Decision Gate (Inputs Needed for Phase 2)

### What the v3.1 Pure Generator-vs-Generator Scenarios Reveal
1. **In 2026 Today, Even With §48E ITC, Bloom Is Not Automatically Cheaper Than Every Rival**: At \$4.50 gas, Bloom w/ §48E (`\$111.6/MWh`) starts roughly tied only with High OCGT (`\$112.7`) while trailing High On-Site CCGT (`\$107.6`) by `+\$4.0/MWh` and High ICE (`\$100.8`) by `+\$10.8/MWh`.
2. **Wright’s Law + US §48E Drives Broad Parity by 2027–2030**: Under Avg LR with §48E, Bloom crosses **Med OCGT & High On-Site CCGT in 2027**, **High ICE & Low OCGT in 2029**, and **Med ICE & Med On-Site CCGT in 2030** (troughing at `\$90.6/MWh` in 2033)—before facing a **+\$14.4/MWh post-2035 ITC cliff** (`\$90.6 → \$105.0/MWh`).
3. **Unsubsidized, Learning Rate Execution Is Decisive**: Without §48E, Avg LR beats High/Med OCGT (`2031/2034`) and High On-Site CCGT (`2033`), while **High LR** is needed to beat **ICE (`2034–2035`)** and **Med On-Site CCGT (`2035`)** at \$4.50 gas.
4. **Realistic GAAP Operating Margins**: Under TCO-consistent pricing (`35%` Product GM + unified `28%` Service GM), 2035 GAAP Operating Margin stabilizes at **~19%–21%** (`\$2.2B–\$3.6B` OpInc at 5 GW/yr), or **34%–44%** (`\$7.0B–\$8.1B` OpInc) under `50/50` savings sharing.

### ⏸️ Decision Gate — Your 4 Calls to Trigger Phase 2 (Cash Flows & Valuation)
1. **TAM & Bloom Market Share Trajectory (2026–2035)**: Annual addressable on-site AI/C&I GW and Bloom share % across your chosen scenarios (including any 2032–2033 §48E pull-forward).
2. **Pricing / Margin Retention Policy**: (a) **35% GAAP Product GM** (~20% OM), (b) **50/50 COGS sharing** (~34%–44% OM), or (c) **dynamic competitive pricing** (higher margin during 2026–2030 scarcity/ITC boom, compressing toward 35%–40% GM post-2033).
3. **CapEx & Dilution**: Factory CapEx per incremental GW (e.g., ~\$250–\$400M/GW), working capital, and annual SBC share dilution % (from 324.3M Q3 2026 diluted shares).
4. **Valuation Parameters**: Target WACC, 2035 exit EV/EBITDA multiple (or terminal growth rate), and base gas price assumption.

### Interactive Visuals & v3.1 Files
* **Full 5-Chart Interactive Dashboard**: [bloom_phase1_dashboard.html](charts/index.html)
* **3-Scenario Side-by-Side Widget**: [bloom_comp_scenarios_inline.html](charts/index.html)
* **Model & Audit Log**: [bloom_phase1_model.py](model.py) | [phase1_audit_log.md](audit_log.md)
* **CSV Datasets**: [historical_financials.csv](data/extended/historical_financials.csv) | [bloom_2035_scenarios.csv](data/extended/bloom_2035_scenarios.csv) | [competitor_capex_3x3.csv](data/extended/competitor_capex_3x3.csv) | [competitor_tco_3x3.csv](data/extended/competitor_tco_3x3.csv) | [gas_sensitivity.csv](data/extended/gas_sensitivity.csv)
