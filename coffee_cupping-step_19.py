# === Stage 19: Избранное ===
# Project: CoffeeCupping
import datetime


class CuppingBatch:
    """Партия кофе с пометкой избранного."""

    def __init__(self, name, country, roast, date):
        self.name = name
        self.country = country
        self.roast = roast
        self.date = date
        self._is_favorite = False

    @property
    def is_favorite(self):
        return self._is_favorite

    def set_favorite(self, favorite):
        self._is_favorite = bool(favorite)

    def toggle_favorite(self):
        self._is_favorite = not self._is_favorite

    def mark_favorite(self):
        self._is_favorite = True

    def unmark_favorite(self):
        self._is_favorite = False


def add_favorite(batches, batch):
    """Добавить партию к избранным."""
    if batch in batches:
        batch.mark_favorite()
    return batches


def remove_favorite(batches, batch):
    """Снять пометку избранного у партии."""
    if batch in batches:
        batch.unmark_favorite()
    return batches


def get_favorite_batches(batches):
    """Вернуть список избранных партий."""
    return [b for b in batches if b.is_favorite]


def is_in_favorites(batches, batch):
    """Проверить, входит ли партия в избранные."""
    return any(b is batch for b in get_favorite_batches(batches))


if __name__ == "__main__":
    batches = [
        CuppingBatch("Ethiopia Yirgacheffe", "Ethiopia", "City", datetime.date(2024, 1, 15)),
        CuppingBatch("Colombia Huila", "Colombia", "Full City", datetime.date(2024, 2, 10)),
    ]

    print("Все партии:")
    for b in batches:
        print(f"  {b.name} | {b.country} | {b.roast} | {b.date}")

    print("\nИзбранные партии (до добавления):")
    for b in get_favorite_batches(batches):
        print(f"  {b.name}")

    batches[0].set_favorite(True)

    print("\nИзбранные партии (после добавления):")
    for b in get_favorite_batches(batches):
        print(f"  {b.name}")

    remove_favorite(batches, batches[0])

    print("\nИзбранные партии (после снятия):")
    for b in get_favorite_batches(batches):
        print(f"  {b.name}")

    batches[0].set_favorite(True)
    batches[1].set_favorite(True)

    print(f"\nВсего партий: {len(batches)}")
    print(f"Всего избранных: {len(get_favorite_batches(batches))}")

    batches[1].toggle_favorite()
    print(f"\nПосле переключения {batches[1].name}: избранных {len(get_favorite_batches(batches))}")
