#!/usr/bin/env python3
"""
Unit Economics Calculation and Institutional Governance Architecture for CAR_CARE Paper 3:
Launching a Low-Capital Service Enterprise Inside an Institutional Host:
A Design Case of a Church-Hosted Rinseless Valet Model in Lagos

Outputs:
1. valet_unit_economics_ledger.csv (contribution margins and break-even sensitivity)
2. Publication-grade 300 DPI figures (p03_fig1 to p03_fig4)
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as patches

def run_calculation():
    data_dir = os.path.dirname(os.path.abspath(__file__))
    
    print("[*] Running Paper 3 unit economics and governance architecture model...")
    
    # -------------------------------------------------------------
    # 1. BASELINE UNIT ECONOMICS (SECTION 4.1 & 4.2)
    # -------------------------------------------------------------
    p_base = 5000.0     # Wash ticket price (NGN)
    s_base = 0.15       # Host facility revenue share fraction (15%)
    cm_base = 450.0     # Consumables (polymer concentrate + tire dressing)
    cl_base = 350.0     # Microfiber laundry overhead
    ci_base = 200.0     # Insurance and mirror tags
    F_base = 260_000.0  # Fixed monthly overhead (NGN)
    
    # Contribution margin
    m_base = p_base * (1.0 - s_base) - cm_base - cl_base - ci_base # 3,250 NGN
    cm_ratio = m_base / p_base # 65.0%
    q_star = F_base / m_base   # 80 washes / month = 20 / Sunday
    
    capacity_service = 23      # Cars per service window (4 technicians)
    capacity_sunday = 23 * 3   # 69 cars per Sunday
    capacity_monthly = 69 * 4  # 276 cars per month
    
    print(f"[*] Baseline Unit Economics: Margin m = NGN {m_base:,.2f} ({cm_ratio*100:.1f}%) | "
          f"Break-Even Q* = {q_star:.1f} washes/mo | Monthly Capacity = {capacity_monthly} washes")

    # -------------------------------------------------------------
    # 2. SENSITIVITY LEDGER
    # -------------------------------------------------------------
    records = []
    prices = [3500.0, 4000.0, 4500.0, 5000.0, 6000.0, 7000.0]
    shares = [0.05, 0.10, 0.15, 0.20, 0.25]
    
    for p in prices:
        for s in shares:
            m = p * (1.0 - s) - cm_base - cl_base - ci_base
            be_vol = F_base / max(1.0, m)
            weekly_vol = be_vol / 4.0
            cap_util_pct = (be_vol / capacity_monthly) * 100.0
            monthly_profit_at_capacity = (capacity_monthly * m) - F_base
            
            records.append({
                "wash_ticket_price_NGN": p,
                "host_share_fraction": s,
                "host_payout_per_wash_NGN": round(p * s, 2),
                "consumables_cost_NGN": cm_base,
                "laundry_cost_NGN": cl_base,
                "insurance_tags_cost_NGN": ci_base,
                "unit_contribution_margin_NGN": round(m, 2),
                "contribution_margin_ratio": round(m / p, 4),
                "monthly_break_even_volume": round(be_vol, 1),
                "weekly_break_even_volume": round(weekly_vol, 1),
                "capacity_utilization_at_breakeven_pct": round(cap_util_pct, 2),
                "monthly_profit_at_full_capacity_NGN": round(monthly_profit_at_capacity, 2)
            })
            
    df_ledger = pd.DataFrame(records)
    ledger_path = os.path.join(os.path.dirname(data_dir), "data", "valet_unit_economics_ledger.csv")
    df_ledger.to_csv(ledger_path, index=False)
    print(f"[+] Exported unit economics ledger to {ledger_path} ({len(df_ledger)} rows)")

    # -------------------------------------------------------------
    # 3. PUBLICATION-GRADE FIGURES (300 DPI)
    # -------------------------------------------------------------
    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Helvetica", "Arial"]
    
    c_navy = "#0F172A"
    c_blue = "#1E40AF"
    c_teal = "#0D9488"
    c_coral = "#E11D48"
    c_amber = "#D97706"
    c_slate = "#475569"

    # FIG 1: Institutional Tension Matrix
    fig, ax = plt.subplots(figsize=(10, 4.8), dpi=300)
    ax.axis("off")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 50)
    
    # Left Box: Entrepreneur Objectives
    ax.add_patch(patches.FancyBboxPatch((4, 25), 42, 21, boxstyle="round,pad=1.5", fc="#EFF6FF", ec=c_blue, lw=2))
    ax.text(25, 42, "ENTREPRENEUR OBJECTIVES", ha="center", weight="bold", color=c_navy, fontsize=9.5)
    ax.text(25, 33, "- Zero commercial real estate rent\n- Captive congregational foot traffic\n- High baseline social trust\n- Rapid low-capital market entry", ha="center", color=c_slate, fontsize=8)
    
    # Right Box: Host Concerns
    ax.add_patch(patches.FancyBboxPatch((54, 25), 42, 21, boxstyle="round,pad=1.5", fc="#FFF1F2", ec=c_coral, lw=2))
    ax.text(75, 42, "HOST INSTITUTION CONCERNS", ha="center", weight="bold", color=c_navy, fontsize=9.5)
    ax.text(75, 33, "- Commercial contamination of sacred space\n- Loud noise and wastewater runoff hazards\n- Key loss, collision, and theft claims\n- Congregational grievance liability", ha="center", color=c_slate, fontsize=8)
    
    # Connector arrows down to solution
    ax.annotate("", xy=(35, 17), xytext=(25, 24), arrowprops=dict(arrowstyle="->", lw=2, color=c_blue))
    ax.annotate("", xy=(65, 17), xytext=(75, 24), arrowprops=dict(arrowstyle="->", lw=2, color=c_coral))
    
    # Bottom Box: Pre-Emptive Governance
    ax.add_patch(patches.FancyBboxPatch((15, 3), 70, 15, boxstyle="round,pad=1.5", fc="#F0FDF4", ec=c_teal, lw=2))
    ax.text(50, 14.5, "PRE-EMPTIVE GOVERNANCE DESIGN SOLUTIONS", ha="center", weight="bold", color=c_teal, fontsize=10)
    ax.text(50, 8.5, "- Locked Exterior Only (Owner Retains Keys)   - Zero Surface Runoff (Polymer Suspension)\n- Silent Hand-Pump Sprayers & Split Microfiber   - Structured Shift Rotation (Guaranteed Worship)\n- Dedicated 15% Host Facility Contribution     - Standardized Vehicle Mirror Tag Protocol", ha="center", color=c_navy, fontsize=8)
    
    fig.suptitle("Figure 1: Hosted Venture Institutional Tension Matrix and Pre-Emptive Governance", fontsize=11, weight="bold", y=0.98)
    fig.tight_layout()
    f1_path = os.path.join(os.path.dirname(data_dir), "figures", "p03_fig1_institutional_tension_matrix.png")
    fig.savefig(f1_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"[+] Generated {f1_path}")

    # FIG 2: Effectual Resource Recombination
    fig, ax = plt.subplots(figsize=(10, 4.2), dpi=300)
    ax.axis("off")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 42)
    
    # Top track: Traditional
    ax.add_patch(patches.FancyBboxPatch((4, 23), 26, 15, boxstyle="round,pad=1", fc="#FEE2E2", ec="#EF4444", lw=1.5))
    ax.text(17, 33, "High Bank Debt", ha="center", weight="bold", color=c_navy, fontsize=9)
    ax.text(17, 28, "Fixed interest drag", ha="center", color=c_slate, fontsize=7.5)
    
    ax.annotate("", xy=(36, 30.5), xytext=(30, 30.5), arrowprops=dict(arrowstyle="->", lw=2, color="#EF4444"))
    
    ax.add_patch(patches.FancyBboxPatch((37, 23), 26, 15, boxstyle="round,pad=1", fc="#FEE2E2", ec="#EF4444", lw=1.5))
    ax.text(50, 33, "Commercial Land Lease", ha="center", weight="bold", color=c_navy, fontsize=9)
    ax.text(50, 28, "Heavy upfront deposit", ha="center", color=c_slate, fontsize=7.5)
    
    ax.annotate("", xy=(69, 30.5), xytext=(63, 30.5), arrowprops=dict(arrowstyle="->", lw=2, color="#EF4444"))
    
    ax.add_patch(patches.FancyBboxPatch((70, 23), 26, 15, boxstyle="round,pad=1", fc="#FEE2E2", ec="#EF4444", lw=1.5))
    ax.text(83, 33, "Heavy Machinery", ha="center", weight="bold", color=c_navy, fontsize=9)
    ax.text(83, 28, "High maintenance & risk", ha="center", color=c_slate, fontsize=7.5)
    
    # Bottom track: Effectual
    ax.add_patch(patches.FancyBboxPatch((4, 4), 26, 15, boxstyle="round,pad=1", fc="#EFF6FF", ec=c_blue, lw=1.5))
    ax.text(17, 14, "Church Social Capital", ha="center", weight="bold", color=c_navy, fontsize=9)
    ax.text(17, 9, "Zero upfront debt", ha="center", color=c_slate, fontsize=7.5)
    
    ax.annotate("", xy=(36, 11.5), xytext=(30, 11.5), arrowprops=dict(arrowstyle="->", lw=2, color=c_teal))
    
    ax.add_patch(patches.FancyBboxPatch((37, 4), 26, 15, boxstyle="round,pad=1", fc="#F0FDF4", ec=c_teal, lw=1.5))
    ax.text(50, 14, "Shared Institutional Bay", ha="center", weight="bold", color=c_navy, fontsize=9)
    ax.text(50, 9, "Zero physical rent", ha="center", color=c_slate, fontsize=7.5)
    
    ax.annotate("", xy=(69, 11.5), xytext=(63, 11.5), arrowprops=dict(arrowstyle="->", lw=2, color=c_teal))
    
    ax.add_patch(patches.FancyBboxPatch((70, 4), 26, 15, boxstyle="round,pad=1", fc="#F0FDF4", ec=c_teal, lw=1.5))
    ax.text(83, 14, "Mobile Rinseless Kits", ha="center", weight="bold", color=c_navy, fontsize=9)
    ax.text(83, 9, "Flexible scale & silent", ha="center", color=c_slate, fontsize=7.5)
    
    fig.suptitle("Figure 2: Effectual Resource Recombination versus Traditional Capital-Intensive Car Wash Entry", fontsize=11, weight="bold", y=0.98)
    fig.tight_layout()
    f2_path = os.path.join(os.path.dirname(data_dir), "figures", "p03_fig2_effectual_recombination.png")
    fig.savefig(f2_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"[+] Generated {f2_path}")

    # FIG 3: Pre-emptive Risk Governance Workflow
    fig, ax = plt.subplots(figsize=(10, 4.2), dpi=300)
    ax.axis("off")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 40)
    
    steps = [
        ("1. Arrival & Intake", "Owner locks car;\nretains vehicle keys;\nno key custody taken", "#EFF6FF", c_blue),
        ("2. Perimeter Tag", "Unique mirror tag hung;\npre-service photos logged;\nallocated to dry bay", "#F0FDF4", c_teal),
        ("3. Detailing Pass", "Polymer spray mist;\nsplit microfiber pass;\nzero water runoff", "#FFFBEB", c_amber),
        ("4. Exit Inspection", "Supervisor check;\nowner unlocks car;\nzero delay departure", "#F3E8FF", "#7C3AED")
    ]
    
    for i, (title, desc, fc, ec) in enumerate(steps):
        x = 5 + i * 24
        ax.add_patch(patches.FancyBboxPatch((x, 10), 20, 22, boxstyle="round,pad=1", fc=fc, ec=ec, lw=1.8))
        ax.text(x + 10, 26, title, ha="center", weight="bold", color=c_navy, fontsize=9)
        ax.text(x + 10, 18, desc, ha="center", color=c_slate, fontsize=7.5)
        if i < 3:
            ax.annotate("", xy=(x + 23.5, 21), xytext=(x + 20.5, 21), arrowprops=dict(arrowstyle="->", lw=2, color=ec))
            
    fig.suptitle("Figure 3: Four-Stage Operational Custody and Risk Governance Workflow", fontsize=11, weight="bold", y=0.98)
    fig.tight_layout()
    f3_path = os.path.join(os.path.dirname(data_dir), "figures", "p03_fig3_risk_governance_workflow.png")
    fig.savefig(f3_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"[+] Generated {f3_path}")

    # FIG 4: Break-Even and Capacity Frontier
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.4), dpi=300)
    
    # Panel 1: Revenue, Cost & Break-even
    q = np.linspace(0, 300, 100)
    rev = q * p_base * (1.0 - s_base)
    tc = F_base + q * (cm_base + cl_base + ci_base)
    prof = rev - tc
    
    ax1.plot(q, rev / 1000.0, color=c_teal, lw=2.0, label="Net Enterprise Revenue")
    ax1.plot(q, tc / 1000.0, color=c_coral, lw=2.0, label="Total Operational Costs")
    ax1.axvline(80, color=c_amber, ls="--", lw=1.5, label="Break-Even Q* = 80 washes")
    ax1.axvline(276, color=c_blue, ls=":", lw=1.8, label="Max Capacity Q_max = 276")
    ax1.scatter([80], [tc[int(80 * 100 / 300)] / 1000.0], color=c_amber, s=60, zorder=5)
    ax1.fill_between(q[q >= 80], tc[q >= 80]/1000.0, rev[q >= 80]/1000.0, color="#D1FAE5", alpha=0.5, label="Operating Profit Zone")
    ax1.set_title("A: Monthly Break-Even and Operating Leverage", fontsize=10, weight="bold")
    ax1.set_xlabel("Monthly Vehicle Washes (Q)", fontsize=8.5)
    ax1.set_ylabel("Thousand NGN", fontsize=8.5)
    ax1.legend(fontsize=8, loc="upper left")
    ax1.grid(True, ls=":", alpha=0.6)
    
    # Panel 2: Profit across Host Share & Ticket Price
    p_samples = [4000.0, 5000.0, 6000.0]
    s_axis = np.linspace(0.05, 0.25, 50)
    for p_val, col in [(4000.0, c_amber), (5000.0, c_blue), (6000.0, c_teal)]:
        m_curve = p_val * (1.0 - s_axis) - cm_base - cl_base - ci_base
        monthly_profit = (capacity_monthly * m_curve) - F_base
        ax2.plot(s_axis * 100.0, monthly_profit / 1000.0, color=col, lw=2.0, label=f"Price = NGN {p_val:,.0f}")
        
    ax2.axvline(15.0, color=c_slate, ls="--", lw=1.2, label="Baseline Share (15%)")
    ax2.set_title("B: Full-Capacity Monthly Profit vs. Host Share", fontsize=10, weight="bold")
    ax2.set_xlabel("Host Facility Revenue Share (%)", fontsize=8.5)
    ax2.set_ylabel("Monthly Profit at Capacity (Thousand NGN)", fontsize=8.5)
    ax2.legend(fontsize=8)
    ax2.grid(True, ls=":", alpha=0.6)
    
    fig.suptitle("Figure 4: Break-Even Economics, Operating Profit Frontier, and Revenue-Sharing Sensitivity", fontsize=11, weight="bold", y=0.98)
    fig.tight_layout()
    f4_path = os.path.join(os.path.dirname(data_dir), "figures", "p03_fig4_breakeven_capacity_dynamics.png")
    fig.savefig(f4_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"[+] Generated {f4_path}")
    print("[✓] Paper 3 unit economics and figures package complete!\n")

if __name__ == "__main__":
    run_calculation()
