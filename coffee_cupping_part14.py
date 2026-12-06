# === Stage 14: Группировка ===
# Project: CoffeeCupping
import collections


def group_coffees_by_country(coffees):
    """Группирует партии кофе по полю 'страна' и считает количество в каждой группе.

    Args:
        coffees: итерируемый объект с объектами партий кофе,
            у которых есть атрибуты 'страна' и 'название'.

    Returns:
        dict, где ключ — страна, значение — список названий партий.
    """
    result = collections.defaultdict(list)
    for coffee in coffees:
        result[coffee['страна']].append(coffee['название'])
    return dict(result)


def count_coffees_by_country(coffees):
    """Группирует партии кофе по стране и подсчитывает количество в каждой группе.

    Args:
        coffees: итерируемый объект с объектами партий кофе.

    Returns:
        dict, где ключ — страна, значение — число партий в этой стране.
    """
    counts = collections.Counter()
    for coffee in coffees:
        counts[coffee['страна']] += 1
    return dict(counts)


def summarize_coffees_by_country(coffees):
    """Группирует партии кофе по стране, считает количество и строит сводку.

    Args:
        coffees: итерируемый объект с объектами партий кофе.

    Returns:
        dict, где ключ — страна, значение — словарь с количеством партий и
        списком названий партий этой страны.
    """
    summary = collections.defaultdict(lambda: {'количество': 0, 'партии': []})
    for coffee in coffees:
        country = coffee['страна']
        summary[country]['количество'] += 1
        summary[country]['партии'].append(coffee['название'])
    return dict(summary)
