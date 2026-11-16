# Ecclesiastical Economics, Homiletics & Creative Labor Suite

This repository serves as the public replication suite, numerical simulation archive, and empirical artifact hub for academic papers in **MINISTRY**.

> **Suite Focus:** Replication packages, labor precarity simulations, covenant ecosystem models, and theological analysis code investigating pastoral economics and generative AI in homiletics.  
> **Author & Lead Researcher:** Ige Fadele (Independent)  
> **ORCID:** [https://orcid.org/0009-0005-7288-5188](https://orcid.org/0009-0005-7288-5188)  

---

## Papers in this Research Suite

| # | Paper Title | Status | Replication Package | DOI / Zenodo |
|---|---|:---:|:---:|:---:|
| **PAPER1** | *African Musician Economic Flight: The Political Economy of Church Instrumentalists in Lagos Megachurches — The Political Economy of Church Instrumentalists in Lagos Megachurches: Labor Precarity, Transit Inflation, and the Covenant Ecosystem Model* | Artifacts & Simulation Ready | [`./papers/paper1`](./papers/paper1) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **PAPER2** | *The Pulpit AI Homiletic Protocol: Guidelines for Seminaries and Pulpits — Guardrails for Seminaries and Pulpits under the Doctrine of Instrumental Subordination* | Artifacts & Simulation Ready | [`./papers/paper2`](./papers/paper2) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **PAPER3** | *Charismata and Oikonomia in Ecclesial Retention: A Theological and Empirical Investigation into Ministry Talent Attrition and Covenant Stewardship — A Theological and Empirical Framework for Mitigating Sacred Creative Labor Attrition in Contemporary Urban Assemblies* | Artifacts & Simulation Ready | [`./papers/paper3`](./papers/paper3) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **PAPER4** | *Algorithmic Synthesis Versus Spirit-Led Exegesis: Artificial Intelligence, Pneumatic Hermeneutics, and Pastoral Authority in Contemporary Pentecostal Ministry — Pneumatological Hermeneutics, Pastoral Labor, and the Limits of Artificial Intelligence in Christian Homiletics* | Artifacts & Simulation Ready | [`./papers/paper4`](./papers/paper4) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |

---

## Repository Architecture

This repository operates as a **modular research monorepo** where each paper is housed in a self-contained subfolder under `papers/`:

```
PUBLICATIONS/MINISTRY/
├── .github/workflows/
│   └── zenodo-subfolder-publish.yml   # Scoped GitHub Action for automated per-paper Zenodo deposits
├── papers/
│   ├── paper1/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── (simulation scripts *.py)  # Deterministic algorithms and numerical routines
│   │   ├── (empirical data *.csv)     # Raw benchmarks and summary statistics
│   │   └── (figures *.png)            # Publication-grade vector-crisp diagrams
│   ├── paper2/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── (simulation scripts *.py)  # Deterministic algorithms and numerical routines
│   │   ├── (empirical data *.csv)     # Raw benchmarks and summary statistics
│   │   └── (figures *.png)            # Publication-grade vector-crisp diagrams
│   ├── paper3/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── (simulation scripts *.py)  # Deterministic algorithms and numerical routines
│   │   ├── (empirical data *.csv)     # Raw benchmarks and summary statistics
│   │   └── (figures *.png)            # Publication-grade vector-crisp diagrams
│   ├── paper4/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── (simulation scripts *.py)  # Deterministic algorithms and numerical routines
│   │   ├── (empirical data *.csv)     # Raw benchmarks and summary statistics
│   │   └── (figures *.png)            # Publication-grade vector-crisp diagrams
├── .gitignore
├── CITATION.cff                       # Collective research suite citation
└── README.md                          # Executive dashboard and paper index
```

---

## Replication & Usage Instructions

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/igefadele/ministry.git
   cd ministry
   ```
2. **Navigate to the Target Paper Package:**
   ```bash
   cd papers/paper1
   ```
3. **Execute Numerical Models & Reproduce Plots:**
   Inspect the paper-specific `README.md` for exact python dependencies, then execute the replication scripts directly.

---

## Citation

To cite this overall research suite, use the metadata below. For paper-specific citations, please reference the `CITATION.cff` inside each paper subfolder.

```bibtex
@misc{fadele2026_ministry_suite,
  title={Ecclesiastical Economics, Homiletics & Creative Labor Suite},
  author={Ige Fadele},
  year={2026},
  howpublished={\url{https://github.com/igefadele/ministry}}
}
```

---
*Maintained under Open Science principles for rigorous academic verification and algorithmic reproducibility.*
