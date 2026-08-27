"""
Reproduces the headline metrics and charts for the Coffee Sales portfolio
project directly from coffeeOrdersData.xlsx (sheet: orders, 1,000 line items).

Usage:
    python scripts/analyze_sales.py
    (dependencies come from requirements.txt)

Outputs:
    outputs/monthly_revenue_trend.png
    outputs/top5_customers.png
    outputs/sales_by_country.png
    outputs/roast_type_share.png
    outputs/metrics_summary.csv
    Printed metrics table on stdout
"""

import pathlib

import matplotlib.pyplot as plt
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parent.parent
XLSX_PATH = ROOT / "coffeeOrdersData.xlsx"
OUTPUT_DIR = ROOT / "outputs"

# Reference palette (dataviz skill, light-mode default): fixed categorical
# hue order, never cycled, plus chart chrome/ink roles.
BLUE = "#2a78d6"
ORANGE = "#eb6834"
AQUA = "#1baf7a"
YELLOW = "#eda100"
INK_PRIMARY = "#0b0b0b"
INK_SECONDARY = "#52514e"
INK_MUTED = "#898781"
GRIDLINE = "#e1e0d9"
BASELINE = "#c3c2b7"
SURFACE = "#fcfcfb"

CATEGORICAL = [BLUE, ORANGE, AQUA, YELLOW]

plt.rcParams.update(
    {
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        "axes.edgecolor": BASELINE,
        "axes.labelcolor": INK_SECONDARY,
        "text.color": INK_PRIMARY,
        "xtick.color": INK_MUTED,
        "ytick.color": INK_MUTED,
        "figure.facecolor": SURFACE,
        "axes.facecolor": SURFACE,
        "savefig.facecolor": SURFACE,
    }
)


def load_orders() -> pd.DataFrame:
    return pd.read_excel(XLSX_PATH, sheet_name="orders")


def style_axes(ax, y_grid=True):
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    for spine in ("left", "bottom"):
        ax.spines[spine].set_color(BASELINE)
    if y_grid:
        ax.yaxis.grid(True, color=GRIDLINE, linewidth=0.8, zorder=0)
        ax.set_axisbelow(True)


def chart_monthly_trend(df: pd.DataFrame) -> pd.Series:
    monthly = df.groupby(df["Order Date"].dt.to_period("M"))["Sales"].sum()

    fig, ax = plt.subplots(figsize=(10, 4.5), dpi=150)
    x = monthly.index.to_timestamp()
    ax.plot(x, monthly.values, color=BLUE, linewidth=2, solid_capstyle="round")
    ax.fill_between(x, monthly.values, color=BLUE, alpha=0.08)
    style_axes(ax)
    ax.set_title(
        "Monthly revenue, Jan 2019 – Aug 2022 (US$)",
        loc="left",
        fontsize=13,
        fontweight="bold",
        color=INK_PRIMARY,
        pad=14,
    )
    ax.set_ylabel("Revenue (US$)")
    ax.margins(x=0.01)
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "monthly_revenue_trend.png")
    plt.close(fig)
    return monthly


def chart_top5_customers(df: pd.DataFrame) -> pd.Series:
    top5 = (
        df.groupby("Customer Name")["Sales"].sum().sort_values(ascending=False).head(5)
    )
    top5 = top5.sort_values()  # ascending so largest bar sits at the top

    fig, ax = plt.subplots(figsize=(8, 4), dpi=150)
    bars = ax.barh(top5.index, top5.values, color=BLUE, height=0.55, zorder=3)
    style_axes(ax, y_grid=False)
    ax.xaxis.grid(True, color=GRIDLINE, linewidth=0.8, zorder=0)
    ax.set_axisbelow(True)
    ax.set_title(
        "Top 5 customers by lifetime revenue (US$)",
        loc="left",
        fontsize=13,
        fontweight="bold",
        color=INK_PRIMARY,
        pad=14,
    )
    for bar, value in zip(bars, top5.values):
        ax.text(
            value + 3,
            bar.get_y() + bar.get_height() / 2,
            f"US${value:,.2f}",
            va="center",
            fontsize=9.5,
            color=INK_SECONDARY,
        )
    ax.set_xlim(0, top5.values.max() * 1.2)
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "top5_customers.png")
    plt.close(fig)
    return top5


def chart_sales_by_country(df: pd.DataFrame) -> pd.Series:
    by_country = df.groupby("Country")["Sales"].sum().sort_values(ascending=False)
    share = by_country / by_country.sum() * 100

    fig, ax = plt.subplots(figsize=(7, 4), dpi=150)
    bars = ax.bar(by_country.index, by_country.values, color=BLUE, width=0.55, zorder=3)
    style_axes(ax)
    ax.set_title(
        "Revenue by country (US$)",
        loc="left",
        fontsize=13,
        fontweight="bold",
        color=INK_PRIMARY,
        pad=14,
    )
    ax.set_ylabel("Revenue (US$)")
    for bar, value, pct in zip(bars, by_country.values, share.values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            value + by_country.values.max() * 0.02,
            f"US${value:,.0f}\n({pct:.1f}%)",
            ha="center",
            va="bottom",
            fontsize=9.5,
            color=INK_SECONDARY,
        )
    ax.set_ylim(0, by_country.values.max() * 1.18)
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "sales_by_country.png")
    plt.close(fig)
    return by_country


def chart_roast_type_share(df: pd.DataFrame) -> pd.Series:
    order = ["Light", "Medium", "Dark"]
    by_roast = df.groupby("Roast Type Name")["Sales"].sum().reindex(order)
    share = by_roast / by_roast.sum() * 100
    colors = [BLUE, ORANGE, AQUA]

    fig, ax = plt.subplots(figsize=(7, 4), dpi=150)
    bars = ax.barh(order, by_roast.values, color=colors, height=0.5, zorder=3)
    style_axes(ax, y_grid=False)
    ax.xaxis.grid(True, color=GRIDLINE, linewidth=0.8, zorder=0)
    ax.set_axisbelow(True)
    ax.invert_yaxis()
    ax.set_title(
        "Revenue share by roast type (US$)",
        loc="left",
        fontsize=13,
        fontweight="bold",
        color=INK_PRIMARY,
        pad=14,
    )
    for bar, value, pct in zip(bars, by_roast.values, share.values):
        ax.text(
            value + by_roast.values.max() * 0.02,
            bar.get_y() + bar.get_height() / 2,
            f"US${value:,.0f} ({pct:.1f}%)",
            va="center",
            fontsize=9.5,
            color=INK_SECONDARY,
        )
    ax.set_xlim(0, by_roast.values.max() * 1.3)
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "roast_type_share.png")
    plt.close(fig)
    return by_roast


def summarise(df: pd.DataFrame) -> pd.DataFrame:
    orders_grouped = df.groupby("Order ID")["Sales"].sum()
    rows = [
        ("Total revenue (US$)", round(df["Sales"].sum(), 2)),
        ("Order line items", len(df)),
        ("Distinct orders", df["Order ID"].nunique()),
        ("Distinct customers", df["Customer ID"].nunique()),
        ("Average order value (US$)", round(orders_grouped.mean(), 2)),
        ("Date range start", df["Order Date"].min().date().isoformat()),
        ("Date range end", df["Order Date"].max().date().isoformat()),
        ("Months covered", df["Order Date"].dt.to_period("M").nunique()),
        ("Countries", df["Country"].nunique()),
        ("Loyalty-card revenue share (%)",
         round(df.loc[df["Loyalty Card"] == "Yes", "Sales"].sum() / df["Sales"].sum() * 100, 1)),
    ]
    return pd.DataFrame(rows, columns=["metric", "value"])


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)
    df = load_orders()

    monthly = chart_monthly_trend(df)
    top5 = chart_top5_customers(df)
    by_country = chart_sales_by_country(df)
    by_roast = chart_roast_type_share(df)

    summary = summarise(df)
    summary.to_csv(OUTPUT_DIR / "metrics_summary.csv", index=False)

    print("=== Headline metrics ===")
    print(summary.to_string(index=False))
    print("\n=== Revenue by country (US$) ===")
    print(by_country.to_string())
    print("\n=== Top 5 customers (US$) ===")
    print(top5.sort_values(ascending=False).to_string())
    print("\n=== Revenue by roast type (US$) ===")
    print(by_roast.to_string())
    print(f"\nCharts and metrics_summary.csv written to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
