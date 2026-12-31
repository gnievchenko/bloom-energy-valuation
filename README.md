# Bloom Energy (`NYSE: BE`) — Multi-Model Valuation Bake-Off (2026–2035)

Independent first-principles valuation comparison of **Bloom Energy (`NYSE: BE`)** across **Gemini**, **Claude**, and **ChatGPT**, built around a shared prompt, a strict House Chart Style, and a standardized 4-file data contract so all three models can be audited and compared head-to-head.

## Repository Architecture

```text
bloom-energy-valuation/
├── index.html                        # Static landing page (GitHub Pages entrypoint)
├── spec/                             # Shared single source of truth for all 3 models
│   ├── prompt_phase1.md              # Phase 1 valuation prompt (historicals, Wright's Law, TCO)
│   ├── chart_style.md                # House Chart Style specification
│   └── data_contract.md              # 4-file CSV/JSON contract for automated diffing
├── models/                           # Strictly isolated per-model work
│   ├── gemini/                       # Complete v3.1 Phase 1 (pure generator-vs-generator)
│   ├── claude/                       # Drop Claude outputs here (on branch model/claude)
│   └── chatgpt/                      # Drop ChatGPT outputs here (on branch model/chatgpt)
├── compare/                          # Automated cross-model comparison layer
│   ├── build_comparison.py           # Validates schemas & builds comparison_data.js + assumptions_diff.md
│   ├── assumptions_diff.md           # Auto-generated side-by-side assumption matrix
│   └── index.html                    # House-Style 3-model comparison dashboard
└── .github/workflows/pages.yml       # Auto-deploys static comparison & model chart packs
```

## Workflow (Preventing Cross-Contamination)

1. Keep `main` clean with `spec/`, `compare/`, and merged model directories.
2. Run each model on its own isolated branch (`model/gemini`, `model/claude`, `model/chatgpt`) and instruct it to write **only** inside `models/<name>/` without reading sibling `models/` folders.
3. Have each model export the 4 standardized files defined in [`spec/data_contract.md`](spec/data_contract.md) into `models/<name>/data/`.
4. Merge branches into `main` and regenerate the comparison layer:

```bash
python3 compare/build_comparison.py
```

5. Open `compare/index.html` locally in any browser (zero build step, works via `file://`) or view live on GitHub Pages.

## Current Model Status

| Model | Phase 1 Status | Model Script | Data Contract (`4/4` files) | Standalone Chart Pack |
| :--- | :---: | :---: | :---: | :---: |
| **Gemini** | Complete (v3.1, Audited) | [`models/gemini/model.py`](models/gemini/model.py) | Ready | [`models/gemini/charts/index.html`](models/gemini/charts/index.html) |
| **Claude** | Awaiting upload | `models/claude/model.py` | Pending | `models/claude/charts/index.html` |
| **ChatGPT** | Awaiting upload | `models/chatgpt/model.py` | Pending | `models/chatgpt/charts/index.html` |
