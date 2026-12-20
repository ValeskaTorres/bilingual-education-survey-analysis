"""Clean the survey export and classify schools against the hours criterion.

Criterion (minimum share of instruction in English, per stage), from an
industry association: early childhood 75%, primary 1/3, lower and upper
secondary 1/4. A school "meets with margin" when every stage clears its
minimum by 10 percentage points or more, "meets at the limit" when it clears
all minimums but not by that margin, and "does not meet" otherwise.
An alternative reading uses a flat 50% cut-off.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "synthetic" / "survey_export.csv"
OUT = ROOT / "results" / "synthetic_summary.md"

MINIMUM = {"infantil": 0.75, "fund1": 1 / 3, "fund2": 0.25, "medio": 0.25}
MARGIN = 0.10


def clean(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    steps = {"submissions": len(df)}
    df = df.dropna(subset=["respondent_id"])
    steps["after removing empty"] = len(df)
    df = df[~df["respondent_id"].str.upper().str.contains("TESTE")]
    steps["after removing tests"] = len(df)
    df = df.drop_duplicates(subset="respondent_id", keep="last")  # latest answer wins
    steps["after removing duplicates"] = len(df)
    return df.reset_index(drop=True), steps


def classify(row: pd.Series) -> str:
    gaps = [row[f"english_share_{s}"] - m for s, m in MINIMUM.items()]
    if min(gaps) < 0:
        return "does not meet"
    return "meets with margin" if min(gaps) >= MARGIN else "meets at the limit"


def pct(part: float, whole: float) -> str:
    return f"{part / whole:.0%}" if whole else "n/a"


def main() -> None:
    df, steps = clean(pd.read_csv(RAW))
    shares = df[[f"english_share_{s}" for s in MINIMUM]]
    df["criterion"] = df.apply(classify, axis=1)
    df["half_or_more"] = shares.mean(axis=1) >= 0.5

    n = len(df)
    counts = df["criterion"].value_counts()
    meets = counts.get("meets with margin", 0) + counts.get("meets at the limit", 0)
    weighted = (df["half_or_more"] * df["units"]).sum() / df["units"].sum()
    cert = df.groupby("half_or_more")["requires_certification"].mean()
    mgmt = df.dropna(subset=["monthly_fee_2027"])

    lines = ["# Synthetic results", "", "## Cleaning", ""]
    lines += [f"- {k}: {v}" for k, v in steps.items()]
    lines += ["", f"## Criterion (n = {n})", ""]
    lines += [f"- {k}: {v} ({pct(v, n)})" for k, v in counts.items()]
    lines += [f"- meets (total): {meets} ({pct(meets, n)})",
              f"- 50% or more in English: {pct(df['half_or_more'].sum(), n)}",
              f"- 50% or more, weighted by units: {weighted:.0%}",
              "", "## Teachers", "",
              f"- certification required, 50%+ schools: {cert.get(True, 0):.0%}",
              f"- certification required, other schools: {cert.get(False, 0):.0%}",
              f"- CLT contracts: {pct((df['teacher_contract'] == 'CLT').sum(), n)}",
              "", f"## Management block (n = {len(mgmt)})", "",
              f"- median monthly fee 2027: R$ {mgmt['monthly_fee_2027'].median():,.0f}",
              f"- do not know their CAC: {pct((~mgmt['knows_cac'].astype(bool)).sum(), len(mgmt))}",
              f"- median CAC (who knows): R$ {mgmt['cac_brl'].median():,.0f}",
              f"- marketing up to 5% of expenses: "
              f"{pct((mgmt['marketing_share'] == 'até 5%').sum(), len(mgmt))}"]
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
