from statistics import median
from typing import Iterable, List


def detect_telemetry_anomalies(
    values: Iterable[float],
    z_threshold: float = 3.0,
) -> List[int]:
    series = list(values)
    if len(series) < 3:
        return []

    med = median(series)
    abs_devs = [abs(v - med) for v in series]
    mad = median(abs_devs)

    if mad == 0.0:
        return [idx for idx, v in enumerate(series) if v != med]

    scale = 1.4826 * mad
    return [
        idx
        for idx, v in enumerate(series)
        if abs(v - med) / scale > z_threshold
    ]