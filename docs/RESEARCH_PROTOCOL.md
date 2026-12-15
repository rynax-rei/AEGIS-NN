# Research Protocol — AEGIS-NN

**Status:** initial protocol; finalize after literature and dataset audit.

## 1. Scope
Neural classification of digital modulation formats from complex baseband I/Q samples, evaluated under varying SNR and channel conditions. Initial work is offline and dataset-based. No RF transmission, interception, or operational radio deployment is in scope.

## 2. Research questions
- RQ1: How does modulation-classification performance vary across SNR levels?
- RQ2: How well do models generalize to channel conditions excluded from training?
- RQ3: What accuracy/robustness gains, if any, justify the latency and model-size cost of more complex architectures?

## 3. Dataset admission
Before use, record the official source, paper citation, version, license/terms, download date, checksum, modulation labels, sample representation, sampling assumptions, SNR metadata and known collection limitations. Do not assume a dataset is suitable merely because it is popular. Keep a dataset manifest in `data/`.

## 4. Split policy
Prefer splits by independent capture, recording, source or channel configuration where identifiers exist. Avoid placing highly correlated segments from the same source recording in both train and test. If the dataset lacks suitable grouping metadata, document that limitation and avoid broad generalization claims. Fit normalization and preprocessing parameters on training data only.

## 5. Input representation
Document whether samples are complex-valued or represented as two real I/Q channels, the number of samples per example, scaling, filtering and any synchronization assumptions. Keep preprocessing identical across baselines unless a method intrinsically requires a documented transform.

## 6. Channel/SNR evaluation
Report clean dataset performance and stratified performance by provided SNR. Where simulation is used, document the channel model and parameter ranges. Treat simulated impairments as controlled stress tests, not proof of performance on real wireless links. Include at least one evaluation condition not used for model selection.

## 7. Baselines
- Conventional classifier on explicitly documented signal features.
- Compact 1D-CNN on I/Q samples.
- Optional residual CNN.
- GRU/LSTM or lightweight attention only when justified by a specific hypothesis and compute budget.

## 8. Metrics
Report overall accuracy, macro-F1, per-class precision/recall, confusion matrix, and per-SNR/per-channel breakdowns. Also report parameter count, checkpoint size, batch-one inference latency and throughput, with hardware and software versions. Include confidence intervals or repeated-seed variation where feasible.

## 9. Experimental controls
- Fix and record random seeds.
- Tune hyperparameters only on validation data.
- Keep the final test split untouched until model selection is complete.
- Use identical data splits and comparable tuning budgets for baselines.
- Save configs, logs, checkpoints and evaluation outputs with run identifiers.

## 10. Publication gate
A paper claim requires a verified literature gap, reproducible experiments, fair baselines, appropriate statistical reporting, ablations and limitations. A small accuracy increase on one random split is not sufficient evidence of novelty.
