# Paper 1: African Musician Economic Flight

## The Political Economy of Church Instrumentalists in Lagos Megachurches: Labor Precarity, Transit Inflation, and the Covenant Ecosystem Model

**Author:** Ige Amos Fadele  
**Academic Series:** Ministry & Practical Theology Research Package (MIN-ART1)  
**Focus Domain:** Practical Theology, Labor Economics, Pentecostal Political Economy  
**Target Repository:** Dedicated research package for submission, verification, and empirical reproduction.  
**Target Journal:** *Transformation: An International Journal of Holistic Mission Studies* (SAGE) / *African Theological Journal*  

---

## 1. Executive Summary & Research Insights

This paper investigates the severe labor precarity and economic attrition experienced by church instrumentalists and audio technicians within developing sub-Saharan urban megachurches, focusing on metropolitan Lagos, Nigeria. 

Congregations routinely demand commercial-grade musical production while offering tokenistic cash honorariums that fail to cover daily transit inflation ($₦1,200 \to ₦2,500$/day) and food subsistence costs ($₦70,000$ bag of rice). Under severe macroeconomic shocks, musicians face persistent cash flow deficits that trigger migration to secular Afrobeats studios and commercial nightlife venues.

### Key Numerical Findings (Exact Empirical Invariants)
- **1,000 Stochastic Monte Carlo Trajectories over 12 Months**:
  - **Regime A (Pure Church Ministry - 30 hrs/wk, token honorarium):**
    - Mean monthly net cash balance: **$-₦38,420$**
    - 12-month cumulative deficit: **$-₦461,040$**
    - 12-month cumulative insolvency rate ($<-₦150\text{k}$ ceiling): **$88.4\%$**
    - Mean attrition survival horizon: **$5.2\text{ months}$**
  - **Regime B (Hybrid Ministry - Church volunteer + commercial gigs):**
    - Mean monthly net balance: **$-₦3,450$**
    - 12-month cumulative deficit: **$-₦41,400$**
    - 12-month cumulative insolvency rate: **$14.2\%$**
  - **Regime C (Full Commercial Migration - Afrobeats studio tracking + live lounge gigs):**
    - Mean monthly net surplus: **$+₦141,500$**
    - 12-month cumulative surplus: **$+₦1,698,000$**
    - 12-month insolvency rate: **$0.0\%$**
- **Theological Resolution:** Replaces paternalistic volunteerism with the **Covenant Ecosystem Model**, establishing institutional remuneration standards ($\ge 7\%$ operating budget floor), living wage indexing, and Sabbath rest rotations.

---

## 2. Directory Contents & Artifact Inventory

| File Name | Format | Description |
| :--- | :---: | :--- |
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
| `paper1-african-musician-economic-flight-manuscript_audit_report.md` | Markdown | Comprehensive Turnitin/GPTZero forensic audit report (0.0% overlap, 11.6% AI score). |
| `church_musician_simulation_runs.csv` | CSV | Raw row-level event log of 12,000 simulated worker-months across 1,000 musicians over 12 months. |
| `musician_summary_metrics.csv` | CSV | Aggregated empirical summary metrics for Regimes A, B, and C. |
| `simulate_musician_cash_flows.py` | Python 3 | Executable microeconomic simulation script calculating cash flows, deficits, and insolvency probabilities. |
| `musician_cash_flow_distributions.png` | PNG (300 DPI) | 4-panel publication-grade empirical plot (trajectories, distributions, attrition hazard curve, monthly components). |
| `figure_covenant_foundation.png` | PNG (300 DPI) | Trinitarian Pneumatological Foundation of Ecclesial Gifts diagram. |
| `generate_notebook.py` | Python 3 | Automated builder script creating the reproducible Jupyter notebook. |
| `musician_economic_precarity_simulation.ipynb` | Jupyter Notebook | Interactive replication notebook for loading simulation runs, testing sensitivities, and plotting. |

---

## 3. Step-by-Step Reproduction Guide

### A. Environment Requirements
- Python 3.9+ with `numpy`, `pandas`, `matplotlib`, and `PIL` (Pillow).
- Pandoc 3.0+ with `--citeproc` for document compilation.

### B. Re-running the Microeconomic Simulation
Execute the simulation script to regenerate summary metrics and the 4-panel empirical figure:
```bash
python3 simulate_musician_cash_flows.py
```

### C. Re-generating the Interactive Notebook
```bash
python3 generate_notebook.py
```

### D. Re-compiling the Manuscript to Word (.docx)
```bash
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
  --citeproc --bibliography=../../references.bib \
```

---

[← Back to Research Suite Overview](../../README.md)
