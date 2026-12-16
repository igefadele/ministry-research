# Ecclesiastical Economics, Homiletics & Creative Labor Suite

This repository houses the public replication packages, empirical datasets, and simulation code for papers in the **MINISTRY** research series.

> **Project Scope:** Theology, Pastoral Economics & Applied AI in Homiletics  
> **Lead Researcher:** Ige Amos Fadele (Independent)  
> **ORCID:** [https://orcid.org/0009-0008-1730-2124](https://orcid.org/0009-0008-1730-2124)  

---

## Papers in this Research Suite

| Paper / Topic Slug | Paper Title | Replication Package | DOI / Zenodo |
|---|---|:---:|:---:|
| **`paper1-african-musician-economic-flight`** | *Paper 1: African Musician Economic Flight: The Political Economy of Church Instrumentalists in Lagos Megachurches: Labor Precarity, Transit Inflation, and the Covenant Ecosystem Model* | [`./papers/paper1-african-musician-economic-flight`](./papers/paper1-african-musician-economic-flight) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper2-pulpit-ai-homiletic-protocol`** | *Paper 2: Pulpit AI Homiletic Protocol: Guardrails for Seminaries and Pulpits under the Doctrine of Instrumental Subordination* | [`./papers/paper2-pulpit-ai-homiletic-protocol`](./papers/paper2-pulpit-ai-homiletic-protocol) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper3-church-talent-retention-research-thesis`** | *Paper 3: Charismata and Oikonomia in Ecclesial Retention: A Theological and Empirical Framework for Mitigating Sacred Creative Labor Attrition in Contemporary Urban Assemblies* | [`./papers/paper3-church-talent-retention-research-thesis`](./papers/paper3-church-talent-retention-research-thesis) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper4-scriptural-exegesis-with-ai-thesis`** | *Paper 4: Algorithmic Synthesis Versus Spirit-Led Exegesis: Pneumatological Hermeneutics, Pastoral Labor, and the Limits of Artificial Intelligence in Christian Homiletics* | [`./papers/paper4-scriptural-exegesis-with-ai-thesis`](./papers/paper4-scriptural-exegesis-with-ai-thesis) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |

---

## Repository Architecture

This repository operates as a **modular research monorepo**. Each publication-ready paper is housed in a self-contained subfolder under `papers/` named after its specific topic:

```
ministry-research/
├── .github/workflows/
│   └── zenodo-subfolder-publish.yml   # Scoped GitHub Action for automated per-paper Zenodo deposits
├── papers/
│   ├── paper1-african-musician-economic-flight/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper2-pulpit-ai-homiletic-protocol/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper3-church-talent-retention-research-thesis/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper4-scriptural-exegesis-with-ai-thesis/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
├── .gitignore
├── CITATION.cff                       # Collective research suite citation
└── README.md                          # Executive dashboard and paper index
```

---

## Zenodo DOI & Archival Releases

Each paper subfolder is archived on Zenodo with a **permanent Zenodo Concept DOI** representing the work across its lifecycle, alongside versioned snapshot DOIs (`<slug>-v<version>`) corresponding to specific peer-reviewed revisions. Reviewers and readers can access the frozen archival snapshots and cite specific versions directly via the Zenodo badges in the table above or the `CITATION.cff` file inside each paper directory.

---

## Replication & Usage Instructions

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/igefadele/ministry-research.git
   cd ministry-research
   ```
2. **Navigate to the Target Paper Package:**
   ```bash
   cd papers/paper1-african-musician-economic-flight
   ```
3. **Execute Numerical Models & Reproduce Plots:**
   Inspect the paper-specific `README.md` for exact dependencies, then execute the replication scripts directly.

---

## Citation

```bibtex
@misc{fadele2026_ministry_suite,
  title={Ecclesiastical Economics, Homiletics & Creative Labor Suite},
  author={Fadele, Ige Amos},
  year={2026},
  howpublished={\url{https://github.com/igefadele/ministry-research}}
}
```

---
*Maintained under Open Science principles for rigorous academic verification and algorithmic reproducibility.*
