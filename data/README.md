# Dataset management

No third-party dataset is committed to this repository.

Before admitting a modulation dataset, record:
- official source URL, original paper/citation, version, license/terms and download date;
- checksum and file inventory;
- modulation label mapping and class balance;
- whether samples are synthetic, captured or mixed;
- I/Q representation, sample rate/length and SNR metadata;
- source recording, channel or generation identifiers needed for leakage-resistant splits;
- preprocessing steps and known limitations.

Keep raw and processed data outside version control unless redistribution is explicitly permitted. Commit only small manifests and reproducible scripts. Do not claim real-world generalization from synthetic-only data.
