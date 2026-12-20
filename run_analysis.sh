#!/usr/bin/env bash
# Generate synthetic data, run the analysis and draw the published-results chart.
set -euo pipefail
python src/generate_synthetic_data.py
python src/analyze.py
python src/plot_published.py
