# Claude Model Outputs

Place Claude's independent Bloom Energy (`NYSE: BE`) Phase 1 & Phase 2 outputs here (ideally on branch `model/claude`):

- `report.md` — Claude's inline-sourced valuation report
- `model.py` — Reproducible calculation script
- `data/assumptions.json`, `data/historical_unit.csv`, `data/wrights_law_2035.csv`, `data/tco_3x3.csv` — Matching [`../../spec/data_contract.md`](../../spec/data_contract.md)
- `charts/index.html` — Optional standalone House-Style chart pack

After adding files, run `python3 compare/build_comparison.py` from the repo root to include Claude in the cross-model comparison charts and assumption diff table.
