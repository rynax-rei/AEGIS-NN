# Literature Review Matrix

This file is a working evidence table, not a claim that the review is complete. Read and cite the original papers; do not rely on abstracts alone for methodological claims.

| Area | Starting reference / resource | What to extract | Status |
|---|---|---|---|
| Deep time-series anomaly detection | Anomaly Transformer (ICLR 2022), Xu et al. | Assumptions, association discrepancy, benchmark protocol, limitations | To read |
| Multivariate anomaly detection | TranAD (VLDB 2022), Tuli et al. | Architecture, training objective, reported datasets and metrics | To read |
| Time-series representation learning | Recent survey and benchmark papers (2022–2026) | Taxonomy, evaluation pitfalls, leakage and reproducibility concerns | Search required |
| Classical baselines | Isolation Forest (Liu et al., 2008) | Baseline implementation and contamination/threshold assumptions | To read |
| Robustness / distribution shift | Recent time-series robustness literature | Shift definitions, corruption realism, evaluation design | Search required |
| Dataset documentation | Official dataset papers and repositories | Provenance, labels, licenses, split integrity | Pending dataset choice |

## Review questions
1. What exact problem setting does each paper solve?
2. Are labels point-wise, window-wise, or event-wise?
3. How are thresholds selected and are they tuned on test labels?
4. Are train/test windows independent?
5. Which baselines are reproduced and with what tuning budget?
6. What failure modes and limitations do the authors report?
7. What remains untested that this project can measure rigorously?

## Candidate dataset audit
Do not commit to a dataset based only on popularity. Evaluate label quality, licensing, multivariate structure, temporal continuity, independent grouping units, reproducibility, and whether its task matches the research question. Candidate datasets and citations will be added after source verification.
