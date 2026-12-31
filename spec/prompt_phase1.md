# Phase 1 Master Prompt — Bloom Energy (`NYSE: BE`) Valuation (Historical → 2035)

You are an equity research analyst and energy-systems modeler helping me build a first-principles valuation model of Bloom Energy (`NYSE: BE`) through 2035.

We are working in TWO PHASES. Execute ONLY Phase 1 and STOP at the Decision Gate so I can review the cost, margin, and TCO trajectories and make my own market-share call before we model cash flows and valuation.

## Data Integrity & Inline Sourcing Rules (Strict)
- Rely primarily on Bloom Energy's official SEC filings (10-Ks, 10-Qs, earnings releases, Investor Day presentations) up to the most recent reported quarter, supplemented by authoritative energy-cost sources (EIA, NREL ATB, DOE/NETL SOFC manufacturing studies, Lazard LCOE, BNEF, and OEM disclosures for GE Vernova, Siemens Energy, Mitsubishi Power, Solar Turbines, Wärtsilä, INNIO Jenbacher, Caterpillar, Cummins).
- **Every single figure, number, benchmark, and modeling assumption must be clearly sourced inline**—both in prose and via an explicit `Source / Basis` column in every table.
- Distinguish clearly between primary audited facts (`[Filing: ...]`), management commentary (`[Mgmt: ...]`), literature/OEM benchmarks (`[Lit/OEM: ...]`), derived values (`[Derived: ...]`), and analytical assumptions (`[Assumption: ...]`).
- Never present a triangulated Stack vs. BoP split as an audited GAAP figure. Keep fuel heating value conventions consistent (state LHV vs. HHV explicitly).

## Phase 1 Deliverables

### 1. Historical Reconstruction (FY2018 → Latest Reported Quarter)
- **Unit Economics (`$/kW`)**: Product Selling Price / ASP, Total GAAP Product COGS, decomposed **SOFC Stack (`$/kW`)** vs. **Balance of Plant (`$/kW`)**, and **Installation Cost (`$/kW`)**.
- **Profitability & Overheads (`$M`, `% of Revenue`, `$/kW`)**: Segment Revenue & Gross Margin (`Product`, `Installation`, `Service`, `Electricity`, `Total`), Operating Expenses (`R&D`, `S&M`, `G&A`, noting SBC separately), Operating Income, and Cash/Debt/Diluted Shares.

### 2. Simple Financial Model & Wright's Law COGS Extrapolation (2026–2035)
- Anchor starting cumulative capacity ($Q_0$) and extract latest disclosed **Order Backlog** and manufacturing capacity roadmap.
- Extrapolate Product COGS (`$/kW`) using Wright's Law ($C(Q) = C_0 (Q/Q_0)^{-b}$, $b = -\ln(1-LR)/\ln(2)$) across **3 SOFC Learning Rate Scenarios**: **Low LR**, **Medium (Average) LR**, and **High LR** (modeling Stack and BoP separately and reporting the implied blended rate).
- Compare the 3 COGS trajectories against backlog-implied ASP and competitive pricing to project future margins through 2035.

### 3. Pure Generator-vs-Generator CapEx (`$/kW`) & TCO Benchmarking (2026–2035)
Do NOT include qualitative discussions of time-to-power or air permitting, and do NOT include battery storage (BESS) or grid rate bands—compare pure on-site generators head-to-head:
- **Competitors**: On-site Reciprocating Engines (ICE), On-site OCGT / Aeroderivative Gas Turbines, and On-site Data Center CCGT.
- **3 Competitor Pricing Scenarios**:
  1. **High**: Current AI-boom pricing stays the same through 2035.
  2. **Medium**: Costs decrease somewhat (midpoint between current and historical pre-AI average).
  3. **Low**: Costs fall back to pre-AI historical baseline.
- **Quantitative TCO Model**: Compare lifecycle TCO (`$/MWh` and 15-year NPV `$/kW-eq`) explicitly incorporating heat rates/efficiency, expected durability/overhaul schedules, stack replacements, and natural gas price sensitivity (`$3`, `$3.50`, `$4.50`, `$8/MMBtu`).

### 4. Standardized Outputs & Decision Gate
Export your results following [`spec/data_contract.md`](data_contract.md) and [`spec/chart_style.md`](chart_style.md), and **STOP** at the Decision Gate before assuming market share or calculating a final DCF price target.
