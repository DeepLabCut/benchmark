"""AnimalPoseTracker submissions for the DeepLabCut multi-animal benchmark.

Predictions were produced on the released test images; the encrypted ground truth
never leaves the benchmark's side. Everything here is data + the loader class the
benchmark crawls for.
"""

import json
import pkgutil
from pathlib import Path

from deeplabcut import benchmark
from deeplabcut.benchmark.benchmarks import FishBenchmark, TriMouseBenchmark

_PACKAGE = __name__


class _Predictions(dict):
    """Prediction table keyed by ``labeled-data/<video>/<frame>.png``.

    The benchmark hands lookups the ground-truth index entry, which can be a Path or
    an absolute path; matching the trailing parts keeps those lookups working no
    matter how the test image was stored.
    """

    def keys(self):
        """Yield test images as Paths, the way the benchmark's index spells them."""
        return [Path(k) for k in dict.keys(self)]

    def _resolve(self, key):
        if dict.__contains__(self, key):
            return key
        parts = Path(str(key)).parts
        for candidate in dict.keys(self):
            cparts = Path(candidate).parts
            if len(cparts) <= len(parts) and tuple(parts[-len(cparts):]) == cparts:
                return candidate
        return None

    def __contains__(self, key):
        return self._resolve(key) is not None

    def get(self, key, default=None):
        found = self._resolve(key)
        return dict.__getitem__(self, found) if found is not None else default

    def __getitem__(self, key):
        found = self._resolve(key)
        if found is None:
            raise KeyError(key)
        return dict.__getitem__(self, found)


def _load(relative_path):
    raw = pkgutil.get_data(_PACKAGE, relative_path)
    if raw is None:
        raise FileNotFoundError(relative_path)
    return _Predictions(json.loads(raw.decode("utf-8")))


class _AnimalRTPoseMixin:
    """Shared loader; subclasses only pick the dataset folder."""

    model_sizes = ("S", "M", "L", "X", "N")
    folder = None

    def names(self):
        return tuple(f"AnimalRTPose-{size} (1000ep)" for size in self.model_sizes)

    def get_predictions(self, name):
        size = name.split("-")[1].split(" ")[0]
        return _load(f"data/{self.folder}/AnimalRTPose-{size}.json")


@benchmark.register
class AnimalRTPoseTriMouse(_AnimalRTPoseMixin, TriMouseBenchmark):
    """AnimalRTPose trained on the TRI-MOUSE release (12 keypoints, 3 animals)."""

    code = "https://github.com/wux024/AnimalPoseTracker"
    folder = "trimice"


@benchmark.register
class AnimalRTPoseFish(_AnimalRTPoseMixin, FishBenchmark):
    """AnimalRTPose trained on the FISH release.

    The model carries ten keypoints; the five the benchmark scores are
    tip, gill, peduncle, caudaltip and dfintip (indices 0, 1, 2, 3 and 6).
    """

    code = "https://github.com/wux024/AnimalPoseTracker"
    folder = "fish"
