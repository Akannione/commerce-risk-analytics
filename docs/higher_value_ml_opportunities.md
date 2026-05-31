# Higher-value ML opportunities (still portfolio-appropriate)

Avoid adding complexity unless it changes decisions. These are the best “next upgrades”:

## 1) Thresholding based on operational capacity (recommended)
- Choose threshold to match how many orders your ops team can intervene on (top K/day).
- Report precision/recall at that threshold (not just AUC).

## 2) Time-based split (recommended)
- Use a chronological split so you can talk about “future” performance credibly.

## 3) Calibration (recommended)
- If you want to interpret probabilities operationally, check calibration (reliability curve).

## 4) Monotonic, interpretable model (optional)
- A constrained model (or simpler features) that ops stakeholders can trust.

## 5) Segment-aware performance (recommended)
- Evaluate PR-AUC and recall by key segments (state, price band) to avoid “average” performance hiding failures.

