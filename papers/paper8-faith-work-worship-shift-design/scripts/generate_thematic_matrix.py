#!/usr/bin/env python3
"""
Qualitative Thematic Codebook Matrix and Visual Governance Models for CAR_CARE Paper 5:
Work Without Forfeiting Worship: Shift Design, Belonging and Wellbeing
Among Faith-Community Employees in a Church-Hosted Service Enterprise

Outputs:
1. qualitative_thematic_codebook.csv (structured codebook across N = 25 interviewees)
2. Publication-grade 300 DPI figures (p05_fig1 to p05_fig4)
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as patches

def run_generation():
    data_dir = os.path.dirname(os.path.abspath(__file__))
    
    print("[*] Running Paper 5 qualitative thematic codebook and visual governance generator...")
    
    # -------------------------------------------------------------
    # 1. GENERATE THEMATIC CODEBOOK MATRIX (N = 25 PARTICIPANTS)
    # -------------------------------------------------------------
    codes = [
        {"theme": "Theme 1: Guaranteed Worship as Recognized Human Dignity",
         "subcode": "Relief from weekend economic exploitation",
         "grounding_count": 22, "technicians_count": 10, "leaders_count": 5, "clients_count": 7,
         "anchor_quote": "In my previous job at a roadside car wash, if you ask for two hours to go to church, the manager fires you on the spot. Here, my shift is planned around service. I am not treated like a machine that only pumps water."},
        {"theme": "Theme 1: Guaranteed Worship as Recognized Human Dignity",
         "subcode": "Institutional affirmation of spiritual identity",
         "grounding_count": 18, "technicians_count": 9, "leaders_count": 4, "clients_count": 5,
         "anchor_quote": "Knowing management protects my worship time makes me feel valued as a human being and a fellow brother in Christ, not merely as cheap labor."},
        {"theme": "Theme 2: The Sacred-Secular Blur: Manual Labor as Ministry",
         "subcode": "Cognitive reframing of detailing as service to worshippers",
         "grounding_count": 20, "technicians_count": 10, "leaders_count": 4, "clients_count": 6,
         "anchor_quote": "When I wash a deacon car while he is praying inside, I am helping him focus on God. He leaves church without stressing over dust or traffic wash bays. It feels like church work, not just hustle."},
        {"theme": "Theme 2: The Sacred-Secular Blur: Manual Labor as Ministry",
         "subcode": "Pastoral framing as youth economic ministry",
         "grounding_count": 15, "technicians_count": 6, "leaders_count": 5, "clients_count": 4,
         "anchor_quote": "We view this enterprise not as commercial intrusion, but as a practical youth ministry keeping young believers productively engaged within the church perimeter."},
        {"theme": "Theme 3: Relational Accountability as Informal Quality Governance",
         "subcode": "Congregational reputation deters slipshod work and theft",
         "grounding_count": 24, "technicians_count": 10, "leaders_count": 5, "clients_count": 9,
         "anchor_quote": "If I miss a spot on a stranger car in town, nothing happens. But if I miss a spot on Pastor vehicle or an usher car, they know my name. We will see each other in Bible study on Tuesday. You have to do clean work."},
        {"theme": "Theme 3: Relational Accountability as Informal Quality Governance",
         "subcode": "Peer pride and mutual fraternal care",
         "grounding_count": 17, "technicians_count": 8, "leaders_count": 3, "clients_count": 6,
         "anchor_quote": "Clients are generous with tips and respectful in their interactions because we worship beside them in the pew during alternate service shifts."},
        {"theme": "Theme 4: The Voice Inhibition Dilemma in Sacred Spaces",
         "subcode": "Hesitancy to contest customer unfairness or fatigue",
         "grounding_count": 19, "technicians_count": 10, "leaders_count": 3, "clients_count": 6,
         "anchor_quote": "Sometimes the sun is very hot during second shift, or a member complains unfairly about a pre-existing scratch. But you cannot argue. If you argue at church, people say you lack Christian character. You just swallow it."},
        {"theme": "Theme 4: The Voice Inhibition Dilemma in Sacred Spaces",
         "subcode": "Spiritualized endurance of workplace physical strain",
         "grounding_count": 16, "technicians_count": 9, "leaders_count": 2, "clients_count": 5,
         "anchor_quote": "Workers fear that complaining about compensation or shift fatigue will be viewed as spiritual rebellion against leadership, creating suppressed frustration."}
    ]
    
    df_codebook = pd.DataFrame(codes)
    codebook_path = os.path.join(os.path.dirname(data_dir), "data", "qualitative_thematic_codebook.csv")
    df_codebook.to_csv(codebook_path, index=False)
    print(f"[+] Saved qualitative codebook matrix to {codebook_path}")

    # -------------------------------------------------------------
    # 2. PUBLICATION-GRADE FIGURES (300 DPI)
    # -------------------------------------------------------------
    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Helvetica", "Arial"]
    
    c_navy = "#0F172A"
    c_blue = "#1E40AF"
    c_teal = "#0D9488"
    c_coral = "#E11D48"
    c_amber = "#D97706"
    c_purple = "#7C3AED"
    c_slate = "#475569"

    # FIG 1: Work-Worship Continuum
    fig, ax = plt.subplots(figsize=(10, 4.5), dpi=300)
    ax.axis("off")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 45)
    
    models = [
        ("UNREGULATED SERVICE WORK", "Complete spiritual exclusion\nWeekend wage prioritized over faith\nAlienation from community life\nHigh employee turnover", "#FFF1F2", c_coral),
        ("HOSTED SHIFT ROTATION", "Structured liturgical guarantee\n100% worship access preserved\nBalanced livelihood and faith\nWorker human dignity affirmed", "#F0FDF4", c_teal),
        ("VOLUNTARY MINISTRY ONLY", "Zero economic remuneration\nUnpaid weekend volunteer labor\nHigh spiritual participation\nSevere financial precarity", "#EFF6FF", c_blue)
    ]
    
    for i, (title, desc, fc, ec) in enumerate(models):
        x = 5 + i * 32
        ax.add_patch(patches.FancyBboxPatch((x, 8), 28, 28, boxstyle="round,pad=1.5", fc=fc, ec=ec, lw=2))
        ax.text(x + 14, 30, title, ha="center", weight="bold", color=c_navy, fontsize=9)
        ax.text(x + 14, 20, desc, ha="center", color=c_slate, fontsize=8)
        
    fig.suptitle("Figure 1: The Work-Worship Interaction Continuum in Weekend Service Trades", fontsize=11, weight="bold", y=0.96)
    fig.tight_layout()
    f1_path = os.path.join(os.path.dirname(data_dir), "figures", "p05_fig1_work_worship_continuum.png")
    fig.savefig(f1_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"[+] Generated {f1_path}")

    # FIG 2: Overlapping Role Identities
    fig, ax = plt.subplots(figsize=(8.5, 5.0), dpi=300)
    ax.axis("off")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 60)
    
    # Congregational identity top
    ax.add_patch(patches.FancyBboxPatch((32, 38), 36, 17, boxstyle="round,pad=1.2", fc="#FFFBEB", ec=c_amber, lw=2))
    ax.text(50, 49, "CONGREGATIONAL BRETHREN", ha="center", weight="bold", color=c_navy, fontsize=10)
    ax.text(50, 43, "Shared Christian faith, prayer, peer fellowship\nCommon spiritual authority and communal norms", ha="center", color=c_slate, fontsize=7.5)
    
    # Technician bottom-left
    ax.add_patch(patches.FancyBboxPatch((8, 8), 36, 17, boxstyle="round,pad=1.2", fc="#EFF6FF", ec=c_blue, lw=2))
    ax.text(26, 19, "EMPLOYEE TECHNICIAN", ha="center", weight="bold", color=c_navy, fontsize=10)
    ax.text(26, 13, "Physical detailing labor, stipend recipient\nSubject to supervisor and customer evaluation", ha="center", color=c_slate, fontsize=7.5)
    
    # Client bottom-right
    ax.add_patch(patches.FancyBboxPatch((56, 8), 36, 17, boxstyle="round,pad=1.2", fc="#F0FDF4", ec=c_teal, lw=2))
    ax.text(74, 19, "MEMBER CLIENT", ha="center", weight="bold", color=c_navy, fontsize=10)
    ax.text(74, 13, "Vehicle owner, commercial service buyer\nExpects premium quality and punctual delivery", ha="center", color=c_slate, fontsize=7.5)
    
    # Arrows
    ax.annotate("", xy=(30, 26), xytext=(45, 37), arrowprops=dict(arrowstyle="<->", lw=2, color=c_amber))
    ax.annotate("", xy=(70, 26), xytext=(55, 37), arrowprops=dict(arrowstyle="<->", lw=2, color=c_amber))
    ax.annotate("", xy=(55, 16.5), xytext=(45, 16.5), arrowprops=dict(arrowstyle="<->", lw=2, color=c_navy))
    ax.text(50, 19, "Commercial\nContract", ha="center", weight="bold", color=c_navy, fontsize=8)
    
    fig.suptitle("Figure 2: Overlapping Social and Economic Role Identities in Faith-Hosted Micro-Enterprises", fontsize=11, weight="bold", y=0.96)
    fig.tight_layout()
    f2_path = os.path.join(os.path.dirname(data_dir), "figures", "p05_fig2_overlapping_role_identities.png")
    fig.savefig(f2_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"[+] Generated {f2_path}")

    # FIG 3: Three-Tier Rotating Shift Schedule
    fig, ax = plt.subplots(figsize=(10, 4.4), dpi=300)
    ax.axis("off")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 45)
    
    headers = [("First Service\n07:00 - 08:45", 35), ("Second Service\n09:00 - 10:45", 58), ("Third Service\n11:00 - 12:45", 81)]
    for text, x in headers:
        ax.text(x, 38, text, ha="center", weight="bold", color=c_navy, fontsize=9)
        
    ax.text(14, 25, "Crew Cohort Alpha", weight="bold", color=c_navy, fontsize=9.5)
    ax.text(14, 12, "Crew Cohort Beta", weight="bold", color=c_navy, fontsize=9.5)
    
    # Alpha blocks
    ax.add_patch(patches.FancyBboxPatch((25, 20), 20, 10, boxstyle="round,pad=0.5", fc="#EFF6FF", ec=c_blue, lw=1.5))
    ax.text(35, 25, "ACTIVE DETAILING", ha="center", va="center", weight="bold", color=c_blue, fontsize=8)
    
    ax.add_patch(patches.FancyBboxPatch((48, 20), 20, 10, boxstyle="round,pad=0.5", fc="#F0FDF4", ec=c_teal, lw=1.5))
    ax.text(58, 25, "IN-SANCTUARY\nWORSHIP", ha="center", va="center", weight="bold", color=c_teal, fontsize=8)
    
    ax.add_patch(patches.FancyBboxPatch((71, 20), 20, 10, boxstyle="round,pad=0.5", fc="#EFF6FF", ec=c_blue, lw=1.5))
    ax.text(81, 25, "ACTIVE DETAILING", ha="center", va="center", weight="bold", color=c_blue, fontsize=8)
    
    # Beta blocks
    ax.add_patch(patches.FancyBboxPatch((25, 7), 20, 10, boxstyle="round,pad=0.5", fc="#F0FDF4", ec=c_teal, lw=1.5))
    ax.text(35, 12, "IN-SANCTUARY\nWORSHIP", ha="center", va="center", weight="bold", color=c_teal, fontsize=8)
    
    ax.add_patch(patches.FancyBboxPatch((48, 7), 20, 10, boxstyle="round,pad=0.5", fc="#EFF6FF", ec=c_blue, lw=1.5))
    ax.text(58, 12, "ACTIVE DETAILING", ha="center", va="center", weight="bold", color=c_blue, fontsize=8)
    
    ax.add_patch(patches.FancyBboxPatch((71, 7), 20, 10, boxstyle="round,pad=0.5", fc="#F0FDF4", ec=c_teal, lw=1.5))
    ax.text(81, 12, "IN-SANCTUARY\nWORSHIP", ha="center", va="center", weight="bold", color=c_teal, fontsize=8)
    
    fig.suptitle("Figure 3: Three-Tier Rotating Shift Schedule Guaranteeing Uninterrupted Worship Access", fontsize=11, weight="bold", y=0.98)
    fig.tight_layout()
    f3_path = os.path.join(os.path.dirname(data_dir), "figures", "p05_fig3_three_tier_shift_schedule.png")
    fig.savefig(f3_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"[+] Generated {f3_path}")

    # FIG 4: Thematic Map
    fig, ax = plt.subplots(figsize=(10, 5.0), dpi=300)
    ax.axis("off")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 50)
    
    ax.add_patch(patches.FancyBboxPatch((4, 27), 42, 18, boxstyle="round,pad=1", fc="#EFF6FF", ec=c_blue, lw=2))
    ax.text(25, 41, "THEME 1: WORSHIP AS DIGNITY", ha="center", weight="bold", color=c_navy, fontsize=9)
    ax.text(25, 33, "- Relief from weekend labor exploitation\n- Priority on sacred spiritual identity\n- Institutional affirmation of worker humanity", ha="center", color=c_slate, fontsize=7.5)
    
    ax.add_patch(patches.FancyBboxPatch((54, 27), 42, 18, boxstyle="round,pad=1", fc="#F0FDF4", ec=c_teal, lw=2))
    ax.text(75, 41, "THEME 2: THE SACRED-SECULAR BLUR", ha="center", weight="bold", color=c_navy, fontsize=9)
    ax.text(75, 33, "- Cleaning cars reframed as practical ministry\n- Cognitive elevation of manual labor on holy ground\n- Youth engagement without disrupting reverence", ha="center", color=c_slate, fontsize=7.5)
    
    ax.add_patch(patches.FancyBboxPatch((4, 4), 42, 18, boxstyle="round,pad=1", fc="#FFFBEB", ec=c_amber, lw=2))
    ax.text(25, 18, "THEME 3: RELATIONAL GOVERNANCE", ha="center", weight="bold", color=c_navy, fontsize=9)
    ax.text(25, 10, "- Congregational peer accountability deters theft\n- Shared church fellowship elevates quality pride\n- Relational trust replaces punitive supervision", ha="center", color=c_slate, fontsize=7.5)
    
    ax.add_patch(patches.FancyBboxPatch((54, 4), 42, 18, boxstyle="round,pad=1", fc="#FFF1F2", ec=c_coral, lw=2))
    ax.text(75, 18, "THEME 4: VOICE INHIBITION DILEMMA", ha="center", weight="bold", color=c_navy, fontsize=9)
    ax.text(75, 10, "- Fear of disputing pay or customer unfairness\n- Complaints misinterpreted as spiritual rebellion\n- Suppressed workplace strain requires safe channel", ha="center", color=c_slate, fontsize=7.5)
    
    # Dynamic interconnectors
    ax.annotate("", xy=(47, 36), xytext=(53, 36), arrowprops=dict(arrowstyle="<->", lw=1.5, color=c_slate))
    ax.annotate("", xy=(47, 13), xytext=(53, 13), arrowprops=dict(arrowstyle="<->", lw=1.5, color=c_slate))
    ax.annotate("", xy=(25, 23), xytext=(25, 26), arrowprops=dict(arrowstyle="<->", lw=1.5, color=c_slate))
    ax.annotate("", xy=(75, 23), xytext=(75, 26), arrowprops=dict(arrowstyle="<->", lw=1.5, color=c_slate))
    
    fig.suptitle("Figure 4: Reflexive Thematic Map Linking Qualitative Themes and Governance Mechanisms", fontsize=11, weight="bold", y=0.98)
    fig.tight_layout()
    f4_path = os.path.join(os.path.dirname(data_dir), "figures", "p05_fig4_thematic_map_work_worship.png")
    fig.savefig(f4_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"[+] Generated {f4_path}")
    print("[✓] Paper 5 thematic matrix and figures package complete!\n")

if __name__ == "__main__":
    run_generation()
