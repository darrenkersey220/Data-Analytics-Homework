```
# Context  [GROUND]
MIT-BIH Arrhythmia DB. Two-channel ambulatory ECG, 360 Hz, 47 patients,
~110k expert beat annotations. Goal of the project: normal vs. abnormal
beat classification with patient-level evaluation. This is task T1:
just load and look.

# Repo (already in this directory)  [GROUND]
  my-project/physionet.org/files/mitdb/1.0.0/                 wfdb records (e.g. 100.dat, 100.hea, 100.atr)
  my-project/physionet.org/files/mitdb/1.0.0/RECORDS          list of record ids to use
  src/  tests/                empty
  notebooks/                  empty

# Task
Build src/ecg_io.py with two functions:
  load_record(record_id: str) -> (signals, fields, annotations)
  plot_record(record_id: str, start_s: float = 0, dur_s: float = 10) -> Path
plot_record saves a PNG to notebooks/qc/{record_id}_{start_s}s.png
showing both channels with beat annotations overlaid as markers.

# Constraints  [CONSTRAIN]
- wfdb + numpy + matplotlib only. No scipy, no sklearn yet.
- load_record must be pure: no plotting, no file writes.
- Read record ids from my-project/physionet.org/files/mitdb/1.0.0/RECORDS; do NOT hard-code.
- Do not modify anything under data/.
- No seaborn; keep matplotlib defaults so it runs headless.

# Plan first  [PLAN-THEN-DIFF]
Propose a 5-step plan. Wait for my OK before editing any file.