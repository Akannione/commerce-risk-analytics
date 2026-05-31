#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

./scripts/run_week2.sh

TARGET="$ROOT/reports/exports/olist_dashboard_extract.csv"

if [ ! -f "$TARGET" ]; then
  echo "Missing Tableau extract: $TARGET"
  exit 1
fi

if [ -d "/Applications/Tableau Public (Apple silicon).app" ]; then
  open -a "Tableau Public (Apple silicon)" "$TARGET"
elif [ -d "/Applications/Tableau Public.app" ]; then
  open -a "Tableau Public" "$TARGET"
elif [ -d "/Applications/Tableau Desktop.app" ]; then
  open -a "Tableau Desktop" "$TARGET"
else
  echo "Could not find Tableau Public/Desktop in /Applications."
  echo "Open Tableau manually and connect to: $TARGET"
  exit 1
fi
