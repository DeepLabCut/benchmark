# AnimalRTPose on the DeepLabCut benchmark

Predictions of the AnimalRTPose models on the official test images of two
benchmarks: **TRI-MOUSE** (3 mice, 12 keypoints) and **FISH** (14 fish, 5 scored
keypoints). Five model sizes were trained on the released training split (1000
epochs each); every entry here predicts on all test images.

| Dataset | Models | Keypoints produced |
|---|---|---|
| TRI-MOUSE | AnimalRTPose-{S,M,L,X,N} | 12 (snout … tailend) |
| FISH | AnimalRTPose-{S,M,L,X,N} | 5 scored (tip, gill, peduncle, caudaltip, dfintip) |

For FISH the released model carries ten keypoints (including dorsal/anal fin
points); only the five the benchmark scores are exported, picked by name from the
model's own keypoint table, never reordered.

## Files

- `animaltracker.py` — loader classes (`AnimalRTPoseTriMouse`, `AnimalRTPoseFish`),
  registered with `@benchmark.register`.
- `data/<dataset>/AnimalRTPose-<size>.json` — one file per model, compact JSON:

```json
{"labeled-data/<video>/<frame>.png": [{"pose": {"snout": [x, y], ...}, "score": 0.92}, ...]}
```

Keys are relative to the dataset root (`labeled-data/<video>/<frame>.png`); the loader
resolves lookups by trailing path parts so absolute paths and `Path` objects work too.

## Reproduce

The raw per-image predictions come from `animalpose-cli predict`; the conversion is
`tools/dlc_benchmark.py` in the AnimalPoseTracker repository plus the keypoint
subset for FISH noted above.

## Not included

- **PARENTING-MOUSE** — the benchmark asks for 17 keypoints per animal (12 adult +
  5 pup) across two animals; the released AnimalRTPose pup model carries the 5 pup
  keypoints only.
- **MARMOSETS** — no released model yet.
