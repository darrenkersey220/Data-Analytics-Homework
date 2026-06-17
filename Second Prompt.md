```
# Context  [GROUND]
MIT-BIH Arrhythmia DB. Two-channel ambulatory ECG, 360 Hz, 47 patients,
~110k expert beat annotations. Goal of the project: normal vs. abnormal
beat classification with patient-level evaluation. T1 is done — src/ecg_io.py has load_record()
and plot_record() working. QC artifact at notebooks/qc/100_0s.png.
This is T2: extract beat-level features into a tidy table for downstream
classification.

# Repo (already in this directory)  [GROUND]
  physionet.org/files/mitdb/1.0.0/                 wfdb records (e.g. 100.dat, 100.hea, 100.atr)
  physionet.org/files/mitdb/1.0.0/RECORDS                list of record ids to use
  src/ecg_io.py                           done — load_record() and plot_record()
  src/features.py                         empty, build this
  tests/test_ecg_io.py                    done
  tests/test_features.py                  empty, build this
  notebooks/qc/100_0s.png                 T1 artifact

# Task
Build src/features.py with one function:
  extract_beats(record_id: str) -> pd.DataFrame
For each annotated beat in the record:
  - Use the annotation R-peak positions from wfdb (do not re-detect)
  - Extract a ±200 ms window around each R-peak (±72 samples at 360 Hz)
  - Compute RR interval (time in seconds to the next beat)
  - Compute basic morphology features from the window:
      peak_amplitude, window_mean, window_std
  - Include the beat label from the annotation (e.g. 'N', 'V', 'A')
  - Include record_id and patient_id (first 3 chars of record_id)
Output: one row per beat with columns:
  record_id, patient_id, beat_idx, rr_interval,
  peak_amplitude, window_mean, window_std, label
Save the result to data/features/{record_id}_beats.parquet

# Constraints  [CONSTRAIN]
- wfdb + numpy + pandas + matplotlib only. No sklearn yet.
- load_record must be pure: no plotting, no file writes.
- Read record ids from my-project/physionet.org/files/mitdb/1.0.0/RECORDS; do NOT hard-code.
- Do not modify anything under data/.
- No seaborn; keep matplotlib defaults so it runs headless.

# Plan first  [PLAN-THEN-DIFF]
Propose a 5-step plan. Wait for my OK before editing any file.

# Verify  [VERIFIER LOOP]
Write tests/test_features.py:
  - extract_beats('100') returns a DataFrame with all required columns
  - No NaN values in any column
  - rr_interval values are all positive floats
  - label column contains at least one 'N' beat
  - Output parquet file exists at data/features/100_beats.parquet
Run pytest -q tests/test_features.py and show output.