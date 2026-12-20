# Bilingual Education Survey: Cleaning & Exploratory Analysis

[Português](README.md) · **English**

Clean a school survey export and classify each school against a public English
instructional-hours criterion.

> **The data in this repository is synthetic**, created by `src/generate_synthetic_data.py`.
> The real results cited below are aggregated and were presented publicly at an industry event.

![Schools by hours criterion](docs/criterion_published_en.png)

## Problem

School surveys are often exported in wide format, with hundreds of columns, duplicate
submissions, test entries and empty answers. Before any analysis, the dataset has to be cleaned
and the answers on instructional hours turned into a clear classification: does the school meet
the sector criterion or not?

## Data

`data/synthetic/survey_export.csv`, created by `src/generate_synthetic_data.py`, with the same
kinds of problems as a real export.

## Tools

Python (pandas, matplotlib)

## Method

1. **Cleaning**: drop empty submissions, test entries and duplicates (latest answer wins).
2. **Criterion**: minimum share of instruction in English per stage, set by an industry
   association (early childhood 75%, primary one third, lower and upper secondary one quarter).
   Each school is classified as "meets with margin", "meets at the limit" or "does not meet".
3. **Alternative reading**: a flat 50% cut-off.
4. **Weighted reading**: results weighted by number of units, since a multi-unit group should not
   count the same as a single school.

## Results presented at an industry event

| Indicator | Result |
|---|---|
| Schools meeting the hours criterion | 65% |
| Schools with 50%+ of instruction in English | 63% |
| Require teacher certification: 50%+ schools / others | 76% / 47% |

## Run it

```bash
pip install -r requirements.txt
./run_analysis.sh
```

The synthetic summary is written to `results/synthetic_summary.md`.

## What I learned

I learned that a survey export has to be treated before it becomes a result: removing tests, duplicates and empty answers changes the final reading. I also learned to look at the same data in more than one way, with the official criterion, an alternative cut-off and weighting by group size, and to explain why each reading exists. Turning it into a simple chart is what made the result easy to communicate.
