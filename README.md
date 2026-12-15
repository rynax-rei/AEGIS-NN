# AEGIS-NN
**Adaptive Edge Intelligence for Robust Multi-Sensor Time-Series Anomaly Detection**

AEGIS-NN is a research project investigating reliable neural anomaly detection for multivariate sensor time series under realistic distribution shifts, missing observations, noise, and constrained inference budgets.

> Research status: **problem formulation and reproducibility scaffold**. No novelty, benchmark result, or publication claim is made yet.

## Research question
Can a compact temporal model maintain useful anomaly-detection performance when sensor streams are degraded or shifted, while remaining efficient enough for edge deployment?

The research will compare classical and neural baselines under controlled, reproducible corruption protocols. A proposed contribution will be retained only if literature review and experiments establish that it is genuinely distinct and useful.

## Initial hypotheses (to be tested, not assumed)
1. Explicitly measuring robustness across corruption severity reveals failure modes hidden by clean-test metrics.
2. Temporal models may improve detection over non-temporal baselines on selected sequence anomalies, but gains may depend on dataset and operating point.
3. Model size and latency create measurable trade-offs with recall and false-alarm rate.

## Planned baselines
- Statistical / persistence baselines
- Isolation Forest or another suitable classical baseline
- 1D-CNN
- GRU or LSTM
- Lightweight Transformer only if justified by dataset size and compute

No architecture is presumed superior. Model selection follows validation-only tuning.

## Evaluation protocol
- Dataset-level train/validation/test separation; avoid leakage across overlapping windows.
- Report precision, recall, F1, PR-AUC where appropriate, false alarms per unit time, and event-level detection delay.
- Report clean and corrupted test performance by corruption type and severity.
- Report parameter count, checkpoint size, and measured inference latency with hardware/software details.
- Include multiple random seeds, confidence intervals where feasible, ablations, and failure analysis.
- Preserve test sets until model and thresholds are fixed.

## Repository structure
```
configs/       experiment configuration
data/          dataset manifests and local-data instructions (no datasets committed)
docs/          literature review, protocol, research log
notebooks/     exploratory analysis only
src/aegis_nn/  reusable package
tests/         unit and integration tests
scripts/       reproducible experiment entry points
```

## Development environment
Primary IDE: **PyCharm**. Python 3.11+ and PyTorch. Install in editable mode:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest
```

PyTorch installation may need a platform-specific command; use the official PyTorch selector for the local CPU/CUDA environment.

## Research integrity
- Use only datasets whose terms permit research use; document versions, licenses, and provenance.
- Never fabricate results or tune on the test set.
- Synthetic data is for pipeline validation, not evidence of real-world generalization.
- Record negative results and failed hypotheses.
- Cite primary papers and dataset documentation.
- Do not describe the work as novel or publication-ready until the evidence supports it.

## Current milestone
**M0 — Research foundation:** define the scope, shortlist datasets, complete a focused literature matrix, and lock an evaluation protocol before training models.

See [Research Protocol](docs/RESEARCH_PROTOCOL.md) and [Literature Review](docs/LITERATURE_REVIEW.md).
