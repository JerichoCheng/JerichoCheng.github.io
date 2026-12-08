# Approved research visualization inputs

These files contain sanitized per-episode metric summaries and stored model-box coordinates used by the four website figures. The owner authorized publication of the reviewed derivatives and descriptions. Raw camera chunks, model weights, robot command logs, credentials and source-machine paths are excluded.

- `replay-summary.json`: registered/replayed coverage, non-exclusive outcomes, joint angular RMS in degrees, separately reported gripper error in millimetres, reconstructed release locations, model bounds and selected per-episode summary fields. Source result SHA256 is retained.
- `replay-trajectories.csv`: complete stored simulated box paths for two episodes, including source-frame index, presentation time and model-frame XYZ in metres. These are model coordinates, not a measured hardware path or inferred end-effector FK.

Verify with Python's standard library:

```sh
python3 scripts/check-research-data.py
```

Replot using NumPy and Matplotlib (offline; no simulator or device):

```sh
python3 scripts/rebuild-evidence-figures.py --out /tmp/replay-figures
```

The source summary is 50 registered records, 48 replayed and two without a grasp segment. Outcome flags overlap and retain the denominator of 50. Joint statistics use 48 per-episode summaries; reconstructed release statistics use 47 points. Final-frame placed requires no contact from either finger, box centre inside model bounds, and tilt below15degrees. These plots do not establish physical insertion, independent calibration, repeated hardware success or a causal policy comparison.

The 96-row policy-evaluation baseline belongs to a different protocol (48 home episodes, two repeats each). It is presented separately in the case; it is not pooled into these replay inputs.
