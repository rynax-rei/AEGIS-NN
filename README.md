# AEGIS-NN
**Adaptive Edge Intelligence for Robust Wireless Communication**

AEGIS-NN is a research project on neural modulation recognition under realistic wireless-channel impairments, with emphasis on robustness and efficient inference. The initial study will investigate whether compact neural models can classify digital modulation schemes reliably across signal-to-noise ratios and channel conditions not seen during training.

> Research status: **research scaffold only**. No model has been trained, no benchmark result or novelty claim is made, and no deployment is claimed.

## Research question
How well do neural modulation classifiers generalize across SNR levels and channel conditions, and what accuracy–robustness–latency trade-off can a compact model achieve?

## Initial hypotheses (to be tested)
1. Random train/test splits across correlated synthetic signal examples can overstate generalization; channel/SNR-aware splits provide a more meaningful test.
2. CNN-based classifiers provide a strong, efficient baseline, while recurrent or attention-based models may help only where temporal structure justifies their additional cost.
3. Robustness measured across held-out channel conditions may differ materially from accuracy measured on familiar channel settings.

## Planned baselines
- Classical signal-processing features with a conventional classifier.
- A compact 1D-CNN operating on I/Q samples.
- A residual CNN baseline if justified.
- GRU/LSTM or lightweight attention model only if it addresses a measured failure mode.

No architecture is presumed superior. Model selection and threshold/hyperparameter tuning must use training/validation data only.

## Evaluation protocol
- Use a documented public modulation dataset and verify its license, label mapping, sample format and provenance before use.
- Keep independent source recordings or channel configurations separated between training, validation and test where dataset structure permits.
- Report accuracy, macro-F1, per-class precision/recall, confusion matrices and calibration where appropriate.
- Stratify results by SNR and evaluate channel conditions held out from training.
- Report parameter count, checkpoint size, measured inference latency and hardware/software details.
- Use multiple seeds where feasible; include ablations and failure analysis.
- Never claim real-world RF robustness from synthetic-only evaluation.

## Repository structure
```
configs/       experiment configuration
data/          dataset manifests and local-data instructions
docs/          literature review, protocol, research log
src/aegis_nn/  reusable package
tests/         unit and integration tests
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

Choose the PyTorch installation command for your local CPU/CUDA environment from the official PyTorch selector.

## Research integrity
- Cite original papers and dataset documentation.
- Record dataset versions, licenses, preprocessing and split IDs.
- Do not fabricate results, tune on the test set or present synthetic channel simulation as field validation.
- Keep the research question and contribution provisional until the literature review and experiments justify them.
