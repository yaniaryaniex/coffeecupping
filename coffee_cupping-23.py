# === Stage 23: Общая сводка ===
# Project: CoffeeCupping
def summarize_batches(batches):
    """Формирует сводку по всем партиям: общее количество,
    распределение по странам и самые свежие записи."""
    if not batches:
        return {
            "total": 0,
            "by_country": {},
            "latest": [],
        }

    by_country = {}
    latest = []
    for batch in batches:
        country = batch.get("country")
        by_country[country] = by_country.get(country, 0) + 1
        if latest is None or batch.get("roast_date", "") > latest[0].get("roast_date", ""):
            latest = [batch]
        elif batch.get("roast_date", "") == latest[0].get("roast_date", ""):
            latest.append(batch)

    return {
        "total": len(batches),
        "by_country": by_country,
        "latest": latest,
    }


def print_batch_summary(summary):
    """Выводит сводку по партиям в читаемом виде."""
    print("=" * 40)
    print("СВОДКА ПО ПАРТИЯМ")
    print("=" * 40)
    print(f"Всего партий: {summary['total']}")
    print("Распределение по странам:")
    for country, count in sorted(summary["by_country"].items(),
                                 key=lambda kv: kv[1], reverse=True):
        print(f"  {country}: {count}")
    print("Самые свежие партии:")
    for batch in summary["latest"]:
        print(f"  {batch.get('name')} ({batch.get('country')}) - "
              f"{batch.get('roast_date')}")
    print("=" * 40)


if __name__ == "__main__":
    sample = [
        {"name": "Ethiopia Yirgacheffe", "country": "Ethiopia",
         "roast": "Medium", "roast_date": "2024-05-01"},
        {"name": "Kenya AA", "country": "Kenya",
         "roast": "Light", "roast_date": "2024-06-15"},
        {"name": "Ethiopia Sidamo", "country": "Ethiopia",
         "roast": "Medium", "roast_date": "2024-06-15"},
    ]
    summary = summarize_batches(sample)
    print_batch_summary(summary)
