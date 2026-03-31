"""
Claude Customer Analysis & Visualization
Generates charts showing:
1. SMEs and startups are the primary beneficiaries of Claude
2. Claude adoption spans far beyond the software industry
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
from pathlib import Path

# --- Config ---
BASE_DIR = Path(__file__).parent
CSV_PATH = BASE_DIR / "claude_customer_companies.csv"
DPI = 300

# Anthropic-inspired palette
COLOR_SME = "#E07A5F"       # warm coral for SME/Startup
COLOR_STARTUP = "#F2A65A"   # lighter warm for Startup detail
COLOR_ENTERPRISE = "#546A7B" # slate for enterprise
COLOR_MEDIUM = "#7B9EA8"    # lighter slate for medium
COLOR_SOFTWARE = "#546A7B"  # muted for software
COLOR_OTHER = "#E07A5F"     # coral for non-software industries
COLOR_BG = "#FAFAFA"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.size": 11,
    "axes.facecolor": COLOR_BG,
    "figure.facecolor": "white",
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def load_data():
    df = pd.read_csv(CSV_PATH)
    df.columns = df.columns.str.strip()
    return df


# ──────────────────────────────────────────────
# Chart 1: Donut — SME & Startup vs Enterprise
# ──────────────────────────────────────────────
def chart_size_donut(df):
    sme_count = df[df["Size"].isin(["Small", "Startup"])].shape[0]
    ent_count = df[df["Size"].isin(["Medium", "Large"])].shape[0]
    total = sme_count + ent_count

    sizes = [sme_count, ent_count]
    labels = [f"SMEs & Startups\n({sme_count})", f"Mid-size &\nEnterprise ({ent_count})"]
    colors = [COLOR_SME, COLOR_ENTERPRISE]
    explode = (0.03, 0)

    fig, ax = plt.subplots(figsize=(8, 8))
    wedges, texts, autotexts = ax.pie(
        sizes, labels=labels, colors=colors, explode=explode,
        autopct="%1.1f%%", startangle=90, pctdistance=0.78,
        wedgeprops=dict(width=0.45, edgecolor="white", linewidth=2),
        textprops=dict(fontsize=13),
    )
    for at in autotexts:
        at.set_fontsize(14)
        at.set_fontweight("bold")

    # Center text
    ax.text(0, 0.05, "64%", ha="center", va="center",
            fontsize=36, fontweight="bold", color=COLOR_SME)
    ax.text(0, -0.12, "SMEs & Startups", ha="center", va="center",
            fontsize=13, color="#333")

    ax.set_title("Majority of Claude Customers Are SMEs and Startups",
                 fontsize=15, fontweight="bold", pad=20)

    fig.tight_layout()
    fig.savefig(BASE_DIR / "chart_size_distribution.png", dpi=DPI, bbox_inches="tight")
    plt.close(fig)
    print("✓ chart_size_distribution.png")


# ──────────────────────────────────────────────
# Chart 2: Horizontal bar — Detailed size breakdown
# ──────────────────────────────────────────────
def chart_size_breakdown(df):
    size_counts = df["Size"].value_counts()
    order = ["Small", "Medium", "Large", "Startup"]
    counts = [size_counts.get(s, 0) for s in order]
    total = sum(counts)
    pcts = [c / total * 100 for c in counts]

    color_map = {
        "Small": COLOR_SME, "Startup": COLOR_STARTUP,
        "Medium": COLOR_MEDIUM, "Large": COLOR_ENTERPRISE,
    }
    colors = [color_map[s] for s in order]

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.barh(order, counts, color=colors, edgecolor="white", height=0.6)

    for bar, count, pct in zip(bars, counts, pcts):
        ax.text(bar.get_width() + 1.5, bar.get_y() + bar.get_height() / 2,
                f"{count}  ({pct:.1f}%)", va="center", fontsize=12, fontweight="bold")

    ax.set_xlabel("Number of Companies", fontsize=12)
    ax.set_xlim(0, max(counts) * 1.25)
    ax.set_title("Company Size Breakdown of Claude Customers",
                 fontsize=15, fontweight="bold", pad=15)
    ax.invert_yaxis()

    # Legend annotation
    ax.annotate("■ SME / Startup     ■ Mid-size / Enterprise",
                xy=(0.5, -0.15), xycoords="axes fraction", ha="center",
                fontsize=11, color="#555")

    fig.tight_layout()
    fig.savefig(BASE_DIR / "chart_size_breakdown.png", dpi=DPI, bbox_inches="tight")
    plt.close(fig)
    print("✓ chart_size_breakdown.png")


# ──────────────────────────────────────────────
# Chart 3: Industry distribution bar
# ──────────────────────────────────────────────
def chart_industry_distribution(df):
    ind_counts = df["Industry"].value_counts().sort_values(ascending=True)
    industries = ind_counts.index.tolist()
    counts = ind_counts.values
    total = counts.sum()

    colors = [COLOR_SOFTWARE if ind == "Software" else COLOR_OTHER for ind in industries]

    fig, ax = plt.subplots(figsize=(11, 7))
    bars = ax.barh(industries, counts, color=colors, edgecolor="white", height=0.7)

    for bar, count in zip(bars, counts):
        ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height() / 2,
                str(count), va="center", fontsize=10, fontweight="bold")

    # Annotation for non-software share
    non_sw = total - ind_counts.get("Software", 0)
    non_sw_pct = non_sw / total * 100
    ax.annotate(
        f"{non_sw_pct:.0f}% of customers are\noutside the software industry",
        xy=(50, 8), fontsize=13, fontweight="bold", color=COLOR_OTHER,
        bbox=dict(boxstyle="round,pad=0.4", fc="#FFF3EE", ec=COLOR_OTHER, lw=1.5),
    )

    ax.set_xlabel("Number of Companies", fontsize=12)
    ax.set_xlim(0, max(counts) * 1.2)
    ax.set_title("Claude Adoption Spans 16 Industries Beyond Software",
                 fontsize=15, fontweight="bold", pad=15)

    # Legend
    from matplotlib.patches import Patch
    legend_elements = [
        Patch(facecolor=COLOR_OTHER, label="Non-Software Industries"),
        Patch(facecolor=COLOR_SOFTWARE, label="Software"),
    ]
    ax.legend(handles=legend_elements, loc="lower right", fontsize=11, framealpha=0.9)

    fig.tight_layout()
    fig.savefig(BASE_DIR / "chart_industry_distribution.png", dpi=DPI, bbox_inches="tight")
    plt.close(fig)
    print("✓ chart_industry_distribution.png")


# ──────────────────────────────────────────────
# Chart 4: Industry × Size stacked bar
# ──────────────────────────────────────────────
def chart_industry_size_cross(df):
    # Group size into two categories for clarity
    df = df.copy()
    df["SizeGroup"] = df["Size"].apply(
        lambda s: "SME & Startup" if s in ("Small", "Startup") else "Mid-size & Enterprise"
    )

    cross = pd.crosstab(df["Industry"], df["SizeGroup"])
    # Ensure column order
    for col in ["SME & Startup", "Mid-size & Enterprise"]:
        if col not in cross.columns:
            cross[col] = 0
    cross = cross[["SME & Startup", "Mid-size & Enterprise"]]
    cross["total"] = cross.sum(axis=1)
    cross = cross.sort_values("total", ascending=True)
    cross = cross.drop(columns="total")

    fig, ax = plt.subplots(figsize=(11, 7))
    industries = cross.index.tolist()
    y = np.arange(len(industries))

    sme_vals = cross["SME & Startup"].values
    ent_vals = cross["Mid-size & Enterprise"].values

    ax.barh(y, sme_vals, color=COLOR_SME, edgecolor="white", height=0.65,
            label="SME & Startup")
    ax.barh(y, ent_vals, left=sme_vals, color=COLOR_ENTERPRISE, edgecolor="white",
            height=0.65, label="Mid-size & Enterprise")

    ax.set_yticks(y)
    ax.set_yticklabels(industries)
    ax.set_xlabel("Number of Companies", fontsize=12)
    ax.set_title("SMEs Dominate Across All Industries Using Claude",
                 fontsize=15, fontweight="bold", pad=15)
    ax.legend(loc="lower right", fontsize=11, framealpha=0.9)

    # Add count labels
    for i in range(len(industries)):
        total = sme_vals[i] + ent_vals[i]
        ax.text(total + 0.5, y[i], str(total), va="center", fontsize=9, fontweight="bold")

    ax.set_xlim(0, max(sme_vals + ent_vals) * 1.15)

    fig.tight_layout()
    fig.savefig(BASE_DIR / "chart_industry_size_cross.png", dpi=DPI, bbox_inches="tight")
    plt.close(fig)
    print("✓ chart_industry_size_cross.png")


# ──────────────────────────────────────────────
# Main
# ──────────────────────────────────────────────
if __name__ == "__main__":
    df = load_data()
    print(f"Loaded {len(df)} companies from {CSV_PATH.name}\n")

    chart_size_donut(df)
    chart_size_breakdown(df)
    chart_industry_distribution(df)
    chart_industry_size_cross(df)

    print("\nAll charts generated successfully!")
