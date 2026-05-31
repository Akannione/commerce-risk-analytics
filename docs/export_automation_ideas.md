# Export / report automation ideas (Week 2 and beyond)

## Week 2 (implemented pattern)
- A single command produces all artifacts:
  - `python -m src.pipelines.week2`
- A shell wrapper runs the same pipeline and prints key output paths:
  - `./scripts/run_week2.sh`
- A Tableau launcher regenerates exports and opens Tableau Public/Desktop:
  - `./scripts/open_tableau_package.sh`

## Next small upgrades (high value)
- Add a `scripts/run_week2.sh` wrapper that:
  - checks folders exist
  - prints where outputs were written
- Add “report index” generator:
  - writes `reports/README.md` linking to executive summary + key charts + tables
- Add a timestamped archive mode:
  - copy outputs to `reports/archive/YYYY-MM-DD/` for versioning
