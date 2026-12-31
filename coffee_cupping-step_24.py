# === Stage 24: Месячный отчёт ===
# Project: CoffeeCupping
from collections import defaultdict
from datetime import datetime


def _parse_date(value):
    if isinstance(value, datetime):
        return value
    text = str(value).strip()
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%m/%d/%Y"):
        try:
            return datetime.strptime(text, fmt)
        except ValueError:
            continue
    return None


def _month_key(date):
    if date is None:
        return None
    return (date.year, date.month)


def _summarize_recordings(recordings):
    totals = defaultdict(float)
    count = 0
    for rec in recordings:
        value = rec.get("score")
        if value is None:
            continue
        totals["sum"] += float(value)
        count += 1
    average = totals["sum"] / count if count else 0.0
    return {"count": count, "average": average, "sum": totals["sum"]}


def _build_month_report(recordings, reference_date=None):
    if reference_date is None:
        reference_date = datetime.now()
    current_month = _month_key(reference_date)
    current = [r for r in recordings if _month_key(r.get("date")) == current_month]
    previous_month = None
    if current_month is not None:
        year, month = current_month
        if month == 1:
            previous_month = (year - 1, 12)
        else:
            previous_month = (year, month - 1)
    previous = [r for r in recordings if _month_key(r.get("date")) == previous_month]
    current_summary = _summarize_recordings(current)
    previous_summary = _summarize_recordings(previous)
    delta = None
    if current_summary["count"] and previous_summary["count"]:
        delta = current_summary["average"] - previous_summary["average"]
    return {
        "report_date": reference_date,
        "current_month": current_month,
        "current": current_summary,
        "previous_month": previous_month,
        "previous": previous_summary,
        "delta": delta,
    }


def monthly_report(recordings, reference_date=None):
    report = _build_month_report(recordings, reference_date)
    delta = report["delta"]
    if delta is not None:
        direction = "up" if delta > 0 else ("down" if delta < 0 else "unchanged")
        report["delta_direction"] = direction
        report["delta_text"] = f"{direction} на {abs(delta):.2f}"
    else:
        report["delta_direction"] = "n/a"
        report["delta_text"] = "нет данных для сравнения"
    return report


if __name__ == "__main__":
    sample = [
        {"date": "2024-01-10", "score": 8.5},
        {"date": "2024-01-15", "score": 9.0},
        {"date": "2024-01-20", "score": 8.8},
        {"date": "2024-02-05", "score": 9.2},
        {"date": "2024-02-12", "score": 9.5},
        {"date": "2024-02-18", "score": 9.1},
    ]
    report = monthly_report(sample, reference_date=datetime(2024, 2, 15))
    print("Текущий месяц:", report["current_month"])
    print("Десятка:", report["current"])
    print("Прошлый месяц:", report["previous_month"])
    print("Прошлый отчёт:", report["previous"])
    print("Разница:", report["delta_text"])
