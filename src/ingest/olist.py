from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.utils.io import ensure_dir, processed_dir, raw_dir


def _find_csvs(folder: Path) -> list[Path]:
    if not folder.exists():
        return []
    return sorted([p for p in folder.iterdir() if p.suffix.lower() == ".csv"])


def main() -> int:
    olist_raw = raw_dir() / "olist"
    csvs = _find_csvs(olist_raw)
    if not csvs:
        raise FileNotFoundError(
            f"No CSVs found in {olist_raw}. Download Olist CSVs and place them there."
        )

    out = ensure_dir(processed_dir() / "olist")
    for csv_path in csvs:
        df = pd.read_csv(csv_path)
        # Keep as-is for week 1; we’ll standardize dtypes and dates after EDA.
        df.to_parquet(out / f"{csv_path.stem}.parquet", index=False)

    print(f"Wrote {len(csvs)} Parquet files to: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

