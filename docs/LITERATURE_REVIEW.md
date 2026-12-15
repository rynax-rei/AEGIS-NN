# Literature Review Matrix

This is a review plan, not a completed literature review. Read and cite original papers and dataset documentation before making methodological or novelty claims.

| Area | Starting point | Questions to answer | Status |
|---|---|---|---|
| Automatic modulation classification | Foundational likelihood-based and feature-based AMC papers | Which assumptions, synchronisation requirements and channel models apply? | To review |
| Deep-learning AMC | CNN-based I/Q classification papers, including work using RadioML datasets | How are samples generated, split and evaluated by SNR? | To review |
| Robustness and domain generalization | Wireless channel/domain-shift and out-of-distribution evaluation literature | Are test channel conditions independent of training? | Search required |
| Efficient inference | Compact CNN, quantization and edge-inference studies | What hardware and latency methodology is reported? | Search required |
| Dataset validity | Original RadioML dataset papers and other official modulation dataset sources | Label quality, synthetic-vs-recorded provenance, licensing and known artifacts | Pending audit |

## Review questions
1. What modulation classes and signal assumptions are covered?
2. Are the examples synthetic, captured, or mixed?
3. How are train/test partitions constructed? Can near-duplicate or correlated samples leak across splits?
4. Are metrics stratified by SNR and channel conditions?
5. Which classical and neural baselines are fairly compared?
6. Are synchronization, frequency offset, timing error and channel assumptions stated?
7. What are the reported failure modes and limitations?
8. Is there a defensible gap beyond rerunning a known CNN on a familiar dataset?

## Dataset decision
Do not select a dataset until its original paper, official repository, license, label semantics and sample-generation process have been checked. RadioML may be a candidate, but its suitability and limitations must be established from primary sources before it becomes the benchmark.
