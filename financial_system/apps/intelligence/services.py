from __future__ import annotations

from statistics import mean, pstdev


def forecast_next_value(history: list[float]) -> float:
    if not history:
        return 0.0
    if len(history) < 3:
        return round(mean(history), 2)
    growth = []
    for i in range(1, len(history)):
        prev = history[i - 1]
        curr = history[i]
        if prev == 0:
            growth.append(0)
        else:
            growth.append((curr - prev) / prev)
    avg_growth = mean(growth) if growth else 0
    prediction = history[-1] * (1 + avg_growth)
    return round(max(prediction, 0), 2)


def detect_outliers(values: list[float], z_threshold: float = 2.0) -> list[float]:
    if len(values) < 3:
        return []
    avg = mean(values)
    sd = pstdev(values)
    if sd == 0:
        return []
    return [value for value in values if abs((value - avg) / sd) >= z_threshold]
