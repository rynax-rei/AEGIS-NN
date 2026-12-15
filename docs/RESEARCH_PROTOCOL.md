# Research Protocol — AEGIS-NN

**Status:** draft protocol; revise after literature review and dataset audit.

## 1. Scope
Study multivariate time-series anomaly detection under sensor degradation and distribution shift, with model efficiency as a secondary axis. The initial work is dataset-agnostic; no operational sensor deployment is claimed.

## 2. Research questions
- RQ1: How much do common temporal neural baselines degrade under missingness, additive noise, drift, and channel-specific corruption?
- RQ2: Do any candidate methods improve the robustness/efficiency trade-off over transparent classical baselines?
- RQ3: Which corruption types and temporal patterns cause systematic false negatives or false alarms?

## 3. Dataset admission criteria
A dataset is admitted only after recording:
- primary source, version, citation, license/terms, and download date;
- sampling rate, channel definitions, units, label semantics, and known collection limitations;
- subject/device/session identifiers and any grouping needed to prevent leakage;
- missing-value conventions and preprocessing decisions.

Prefer at least two datasets from distinct collection settings before making broad generalization claims. Do not combine datasets until label and channel semantics are understood.

## 4. Split policy
Use official splits when they are defensible. Otherwise split by the highest independent grouping unit available (e.g., machine, subject, session, or chronological block). Never randomly split overlapping windows from the same sequence across train and test. Fit normalization and imputation parameters on training data only.

## 5. Windowing and labels
Document window length, stride, label aggregation, and treatment of anomalies crossing window boundaries. Report both point/window metrics and event-level metrics where labels support them. Do not silently convert uncertain labels into ground truth.

## 6. Corruption protocol
Apply corruptions to held-out evaluation data only, with deterministic seeds and recorded severity:
- missing observations / contiguous gaps;
- additive measurement noise;
- gradual sensor bias or drift;
- channel dropout;
- bounded scale changes.

Keep clean test performance as a separate reference. Synthetic corruption tests robustness to specified transformations only; it does not establish resistance to every real-world fault.

## 7. Baselines
Start with persistence/statistical thresholds and Isolation Forest. Neural baselines: 1D-CNN and GRU/LSTM. Add a compact Transformer only if sequence length and sample size justify its compute cost. Tune all methods using validation data under a documented search budget.

## 8. Metrics
Report precision, recall, F1, PR-AUC (when score outputs permit), false alarms per hour or equivalent exposure-normalized rate, event detection delay, parameter count, checkpoint size, and inference latency. State the threshold-selection rule and positive-class prevalence. Accuracy alone is insufficient for imbalanced anomaly data.

## 9. Statistical practice
Use multiple seeds. Report mean and dispersion; use confidence intervals or paired tests when sample structure supports them. Avoid treating correlated windows as independent samples. Include per-dataset and per-corruption results, not only a pooled headline number.

## 10. Ablations and failure analysis
Ablate the proposed mechanism, temporal context, corruption augmentation, and any uncertainty component separately. Inspect false positives/negatives and performance by channel or event type where possible. Record negative results.

## 11. Reproducibility checklist
- pinned environment and configuration;
- immutable dataset version / manifest;
- fixed seeds and deterministic settings where feasible;
- split IDs and preprocessing parameters;
- exact command, hardware, runtime, and checkpoint hash;
- complete metrics and plots generated from saved predictions.

## 12. Publication gate
A manuscript may be drafted as a research paper only after the related-work review identifies a defensible gap, baselines are faithfully implemented, experiments are complete, and limitations are explicit. Publication venue selection follows evidence and scope—not the other way around.
