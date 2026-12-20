"""Chart the published (aggregated) result: schools by hours criterion.

Source: results/published_summary.csv, figures already presented in a public
talk. No respondent-level data is used.
"""
from pathlib import Path

import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
INK, MUTED = "#191919", "#666666"
# Ordinal categories: one blue ramp, dark = best; "does not meet" in neutral gray.
COLORS = ["#1757ac", "#84b9f3", "#c8c8c8"]


TEXT = {
    "pt": {"groups": ["Atende com folga", "Atende no limite", "Não atende"], "unit": "escolas",
           "title": "65% das escolas atendem ao critério de carga horária em inglês",
           "note": "Pesquisa de 2026 com escolas e grupos educacionais. "
                   "Resultado apresentado em evento do setor."},
    "en": {"groups": ["Meets with margin", "Meets at the limit", "Does not meet"], "unit": "schools",
           "title": "65% of schools meet the English instructional-hours criterion",
           "note": "2026 survey of schools and school groups. "
                   "Result presented at an industry event."},
}


def draw(df: pd.DataFrame, lang: str) -> None:
    t = TEXT[lang]
    fig, ax = plt.subplots(figsize=(9, 2.6), dpi=150)
    left = 0.0
    for (_, row), color, group in zip(df.iterrows(), COLORS, t["groups"]):
        ax.barh(0, row["share"] - 0.004, left=left, color=color, height=0.5)
        ax.text(left + row["share"] / 2, 0.42, group, ha="center",
                va="bottom", fontsize=10, color=INK)
        ax.text(left + row["share"] / 2, 0, f"{row['share']:.0%}",
                ha="center", va="center", fontsize=12,
                color="white" if color == COLORS[0] else INK)
        left += row["share"]
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.4, 0.8)
    ax.axis("off")
    ax.set_title(t["title"],
                 loc="left", fontsize=12, color=INK, pad=8)
    fig.text(0.125, 0.02, t["note"], fontsize=8, color=MUTED)
    out = ROOT / "docs" / f"criterion_published_{lang}.png"
    fig.savefig(out, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved {out.name}")


def main() -> None:
    df = pd.read_csv(ROOT / "results" / "published_summary.csv")
    for lang in TEXT:
        draw(df, lang)


if __name__ == "__main__":
    main()
