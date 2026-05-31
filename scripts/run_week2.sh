#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

PY="${PY:-.venv/bin/python}"

if [ ! -x "$PY" ]; then
  echo "Python not found at: $PY"
  echo "Activate venv or set PY=/path/to/python"
  exit 1
fi

echo "Running Week 2 pipeline..."
"$PY" -m src.pipelines.week2

echo ""
echo "Key outputs:"
echo "- reports/executive_summary.md"
echo "- reports/exports/olist_dashboard_extract.parquet"
echo "- reports/figures/"
echo "- reports/README.md"

