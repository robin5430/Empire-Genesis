#!/usr/bin/env bash
# Reproduziert alle berechneten Artefakte von V010 in der richtigen Reihenfolge.
set -euo pipefail
cd "$(dirname "$0")"
python3 test_finmodel.py
python3 screen.py > /dev/null          # MASTER_IDEA_DATABASE.csv, ELIMINATION_LOG.csv (R2), (TOP_50 separat)
python3 build_sources.py               # SOURCES.csv
python3 run_r4.py > /dev/null          # FINANCIAL_MODELS.csv, scaling_requirements.csv
python3 scorecard.py                   # FINAL_SCORECARD.csv + Sensitivität
python3 funnel.py                      # TOP_25..TOP_3, ELIMINATION_LOG (R3-R7)
python3 stress_doc.py                  # STRESS_TESTS.md
python3 exit_model.py > /dev/null      # exit_tables.md
