# Faith, Work, and Ethics

This repository houses the public replication packages, empirical datasets, and simulation code for published and submitted papers in this research theme.

> **Theme Scope:** Ecclesiological Stewardship, Homiletic Ethics, and Faith-Work Enterprise Governance.

> **Lead Researcher:** Ige Amos Fadele  
> **ORCID:** [https://orcid.org/0009-0008-1730-2124](https://orcid.org/0009-0008-1730-2124)  

---

## Papers in this Research Suite

| Paper / Topic Slug | Paper Title | Replication Package | DOI / Zenodo |
|---|---|:---:|:---:|
| **`paper1-african-musician-economic-flight`** | *African Musician Economic Flight: The Political Economy of Church Instrumentalists in Lagos Megachurches* | [`./papers/paper1-african-musician-economic-flight`](./papers/paper1-african-musician-economic-flight) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper2-pulpit-ai-homiletic-protocol`** | *The Pulpit AI Homiletic Protocol: Guidelines for Seminaries and Pulpits* | [`./papers/paper2-pulpit-ai-homiletic-protocol`](./papers/paper2-pulpit-ai-homiletic-protocol) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper3-church-talent-retention-research-thesis`** | *Charismata and Oikonomia in Ecclesial Retention: A Theological and Empirical Investigation into Ministry Talent Attrition and Covenant Stewardship* | [`./papers/paper3-church-talent-retention-research-thesis`](./papers/paper3-church-talent-retention-research-thesis) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper4-scriptural-exegesis-with-ai-thesis`** | *Algorithmic Synthesis Versus Spirit-Led Exegesis: Artificial Intelligence, Pneumatic Hermeneutics, and Pastoral Authority in Contemporary Pentecostal Ministry* | [`./papers/paper4-scriptural-exegesis-with-ai-thesis`](./papers/paper4-scriptural-exegesis-with-ai-thesis) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper5-faith-ethics-affiliate-persuasion`** | *The Ethics of Persuasion and Commission-Driven Promotion in Faith-Based and Non-Profit Ecosystems: A Theological and Moral Inquiry* | [`./papers/paper5-faith-ethics-affiliate-persuasion`](./papers/paper5-faith-ethics-affiliate-persuasion) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper6-church-governance-affiliate-models`** | *Affiliate Models for Faith-Based Digital Creators: An Ecclesiastical Governance Framework for Financial Integrity and Transparency* | [`./papers/paper6-church-governance-affiliate-models`](./papers/paper6-church-governance-affiliate-models) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper7-entrepreneurship-church-hosted-valet-case`** | *Launching a Low-Capital Service Enterprise Inside an Institutional Host: A Design Case of a Church-Hosted Rinseless Valet Model in Lagos* | [`./papers/paper7-entrepreneurship-church-hosted-valet-case`](./papers/paper7-entrepreneurship-church-hosted-valet-case) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper8-faith-work-worship-shift-design`** | *Work Without Forfeiting Worship: Shift Design, Belonging and Wellbeing Among Faith-Community Employees in a Church-Hosted Service Enterprise* | [`./papers/paper8-faith-work-worship-shift-design`](./papers/paper8-faith-work-worship-shift-design) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |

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
│   ├── paper5-faith-ethics-affiliate-persuasion/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper6-church-governance-affiliate-models/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper7-entrepreneurship-church-hosted-valet-case/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper8-faith-work-worship-shift-design/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
├── .gitignore
├── CITATION.cff                       # Collective research suite citation
└── README.md                          # Executive dashboard and paper index
```
