# === Stage 25: Скользящее среднее ===
# Project: CoffeeCupping
import statistics
from collections import defaultdict


def moving_average(values, window):
    if window is None or window <= 0:
        raise ValueError("window должен быть положительным числом")
    if not values:
        return []
    result = []
    for i in range(len(values)):
        start = max(0, i - window + 1)
        chunk = values[start: i + 1]
        result.append(statistics.mean(chunk))
    return result


def moving_average_by_party(party_values, window):
    grouped = defaultdict(list)
    for party_name, scores in party_values.items():
        grouped[party_name].append(scores)

    averages = {}
    for party_name, scores in grouped.items():
        averages[party_name] = moving_average(scores, window)

    return averages


def moving_average_by_party_last(party_values, window):
    grouped = defaultdict(list)
    for party_name, scores in party_values.items():
        grouped[party_name].append(scores)

    last_averages = {}
    for party_name, scores in grouped.items():
        averaged = moving_average(scores, window)
        last_averages[party_name] = averaged[-1] if averaged else None

    return last_averages
