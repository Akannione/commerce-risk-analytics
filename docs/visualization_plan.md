# Visualization plan (executive + operational)

Goal: produce a small, consistent set of visuals that answer:
1) How big is the problem?
2) What drives it?
3) Where should we act first?
4) How do we measure improvement?

## Standard figure set (Week 2)

### Executive (top-of-deck)
1) Late delivery rate over time (line)
2) Late delivery rate by state (bar: top 10)
3) Business impact proxy (bar: late vs on-time, e.g., review score / refund proxy if available)

### Operational diagnostics (actionable)
4) Late delivery by price band (bar)
5) Late delivery by freight ratio band (bar)
6) Late delivery by weekday (bar)
7) “Where delays cluster”: heatmap customer_state × seller_state (top states only)

### Modeling communication (keep it simple)
8) Model performance summary table (baseline vs RF): PR-AUC, ROC-AUC, precision/recall at threshold
9) Feature importance (RF) with plain-English interpretation bullets

## Visual style rules (portfolio professionalism)
- One theme: consistent colors, fonts, titles, and saved size (e.g., 1400×800)
- Every chart includes:
  - “What does this mean?” 1–2 sentence caption
  - metric definition or footnote if needed

