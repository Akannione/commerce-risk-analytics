from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.utils.io import ensure_dir, processed_dir, raw_dir


def main() -> int:
    paysim_raw = raw_dir() / "paysim"
    candidates = []
    if paysim_raw.exists():
        candidates = sorted([p for p in paysim_raw.iterdir() if p.suffix.lower() == ".csv"])

    if not candidates:
        raise FileNotFoundError(
            f"No CSV found in {paysim_raw}. Download PaySim and place the CSV there."
        )

    csv_path = candidates[0]
    df = pd.read_csv(csv_path)
    out = ensure_dir(processed_dir() / "paysim")
    df.to_parquet(out / f"{csv_path.stem}.parquet", index=False)
    print(f"Wrote Parquet to: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

