"""Generate a synthetic export of a school survey on bilingual education.

Same shape as a real survey export (one row per submission, wide columns),
but all answers are invented and there is no contact data. Duplicates,
test entries and empty submissions are injected on purpose.

Usage:
    python src/generate_synthetic_data.py [--seed 3]
"""
from __future__ import annotations

import argparse
import random
from pathlib import Path

import pandas as pd

OUT = Path(__file__).resolve().parents[1] / "data" / "synthetic" / "survey_export.csv"
STAGES = ["infantil", "fund1", "fund2", "medio"]


def respondent(rid: int, rng: random.Random) -> dict:
    is_group = rng.random() < 0.3
    units = rng.randint(2, 17) if is_group else 1
    strong = rng.random() < 0.6  # schools with a strong English program
    row = {
        "submission_id": f"SUB{rid:03d}",
        "respondent_id": f"RESP{rid:03d}",
        "respondent_type": "group" if is_group else "school",
        "units": units,
        "students": units * rng.randint(250, 900),
        "monthly_fee_2027": rng.randint(10, 110) * 100,
        "knows_cac": rng.random() > 0.45,
        "cac_brl": rng.randint(5, 300) * 10,
        "marketing_share": rng.choice(["até 5%", "6% a 10%", "mais de 10%"]),
        "teacher_contract": "CLT" if rng.random() < 0.97 else "PJ",
        "requires_certification": rng.random() < (0.75 if strong else 0.45),
    }
    for stage in STAGES:
        base = rng.uniform(0.45, 0.9) if strong else rng.uniform(0.1, 0.45)
        if stage == "infantil" and strong:  # early years usually have the most English
            base = rng.uniform(0.7, 1.0)
        row[f"english_share_{stage}"] = round(min(base + rng.uniform(-0.1, 0.1), 1), 2)
    if not row["knows_cac"]:
        row["cac_brl"] = None
    if rng.random() < 0.25:  # skipped the management block
        for col in ["monthly_fee_2027", "cac_brl", "marketing_share"]:
            row[col] = None
    return row


def generate(seed: int) -> pd.DataFrame:
    rng = random.Random(seed)
    rows = [respondent(i, rng) for i in range(1, 49)]
    rows += [dict(rng.choice(rows), submission_id=f"DUP{i:02d}") for i in range(1, 15)]
    rows += [{"submission_id": f"TST{i}", "respondent_id": "TESTE", "respondent_type": "school"}
             for i in range(1, 5)]
    rows += [{"submission_id": f"EMP{i}"} for i in range(1, 6)]
    rng.shuffle(rows)
    return pd.DataFrame(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--seed", type=int, default=3)
    args = parser.parse_args()
    df = generate(args.seed)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    print(f"Wrote {len(df)} submissions to {OUT}")


if __name__ == "__main__":
    main()
