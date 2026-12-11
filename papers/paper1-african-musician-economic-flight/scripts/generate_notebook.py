#!/usr/bin/env python3
"""
Generates the interactive replication Jupyter Notebook for MINISTRY Paper 1:
MINISTRY/musician_economic_precarity_simulation.ipynb
Uses standard library json to ensure zero-dependency generation.
"""

import json
import os

def create_notebook():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    nb_path = os.path.join(script_dir, "musician_economic_precarity_simulation.ipynb")
    
    cells = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# Empirical Microeconomic Simulation of Church Musician Precarity\n",
                "## Modeling Cash Flow Deficits, Transit Inflation, and Attrition Flight in Urban Lagos\n",
                "\n",
                "**Author:** Ige Fadele  \n",
                "**Companion Paper:** *African Musician Economic Flight: The Political Economy of Church Instrumentalists in Lagos Megachurches* (MIN-ART1)  \n",
                "**Location:** Metropolitan Lagos, Nigeria  \n",
                "**Methodology:** Stochastic Monte Carlo cash flow simulation (1,000 simulated workers over 12 months) across 3 labor regimes.\n"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "import csv\n",
                "import math\n",
                "import random\n",
                "import os\n",
                "\n",
                "# Set fixed seed for exact replication\n",
                "random.seed(42)\n",
                "print('[*] Simulation environment initialized.')\n"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### 1. Load Simulation Runs and Verify Metrics\n",
                "We load `church_musician_simulation_runs.csv` and inspect monthly deficit trajectories.\n"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "runs_path = '../data/church_musician_simulation_runs.csv'\n",
                "with open(runs_path, 'r') as f:\n",
                "    reader = csv.DictReader(f)\n",
                "    rows = list(reader)\n",
                "\n",
                "print(f'[+] Successfully loaded {len(rows)} simulated monthly event records across 1,000 workers.')\n",
                "sample_row = rows[0]\n",
                "for k, v in sample_row.items():\n",
                "    print(f'    {k}: {v}')\n"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### 2. Summary Statistics by Regime\n",
                "Comparing cumulative month-12 balances and insolvency attrition probabilities.\n"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "summary_path = '../data/musician_summary_metrics.csv'\n",
                "with open(summary_path, 'r') as f:\n",
                "    reader = csv.reader(f)\n",
                "    for row in reader:\n",
                "        print(f'{row[0]:<35} | {row[1]:<20} | {row[2]:<15} | {row[3]:<20}')\n"
            ]
        }
    ]
    
    nb_content = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "name": "python",
                "version": "3.9.0"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 4
    }
    
    with open(nb_path, "w") as f:
        json.dump(nb_content, f, indent=2)
        
    print(f"[+] Replication notebook generated successfully: {nb_path}")

if __name__ == "__main__":
    create_notebook()
