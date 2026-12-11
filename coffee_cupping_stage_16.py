# === Stage 16: Быстрые фильтры ===
# Project: CoffeeCupping
import datetime

TODAY = datetime.date.today()


def is_date_expired(date):
    if date is None:
        return False
    return date < TODAY


def is_date_today(date):
    if date is None:
        return False
    return date == TODAY


def is_date_this_week(date):
    if date is None:
        return False
    return date >= TODAY - datetime.timedelta(days=6)


def filter_batches_by_date(batches, filter_type):
    results = []
    for batch in batches:
        date = batch.get("roast_date") or batch.get("date")
        if filter_type == "today" and is_date_today(date):
            results.append(batch)
        elif filter_type == "this_week" and is_date_this_week(date):
            results.append(batch)
        elif filter_type == "expired" and is_date_expired(date):
            results.append(batch)
    return results


if __name__ == "__main__":
    sample_batches = [
        {"name": "Ethiopia", "country": "Ethiopia", "roast": "Medium", "roast_date": TODAY},
        {"name": "Colombia", "country": "Colombia", "roast": "Light", "roast_date": TODAY - datetime.timedelta(days=3)},
        {"name": "Brazil", "country": "Brazil", "roast": "Dark", "roast_date": TODAY - datetime.timedelta(days=30)},
        {"name": "Kenya", "country": "Kenya", "roast": "Medium", "roast_date": TODAY - datetime.timedelta(days=100)},
    ]

    print("Сегодня:")
    for b in filter_batches_by_date(sample_batches, "today"):
        print(" ", b["name"])

    print("На этой неделе:")
    for b in filter_batches_by_date(sample_batches, "this_week"):
        print(" ", b["name"])

    print("Просроченные:")
    for b in filter_batches_by_date(sample_batches, "expired"):
        print(" ", b["name"])
