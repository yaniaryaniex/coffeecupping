# === Stage 13: Теги ===
# Project: CoffeeCupping
import re
from dataclasses import dataclass, field
from datetime import date


@dataclass
class PartyTag:
    tag: str


def normalize_tag(raw: str) -> str:
    cleaned = re.sub(r"\s+", " ", str(raw).strip()).strip("#").strip()
    return cleaned.lower() if cleaned else cleaned


@dataclass
class CoffeeParty:
    name: str
    country: str
    roast: str
    roast_date: date
    tags: list = field(default_factory=list)

    def add_tag(self, raw: str) -> bool:
        normalized = normalize_tag(raw)
        if not normalized:
            return False
        if normalized in self.tags:
            return False
        self.tags.append(normalized)
        return True

    def remove_tag(self, raw: str) -> bool:
        normalized = normalize_tag(raw)
        if normalized not in self.tags:
            return False
        self.tags.remove(normalized)
        return True

    def has_tag(self, raw: str) -> bool:
        return normalize_tag(raw) in self.tags

    def search_tags(self, query: str) -> list:
        query = normalize_tag(query)
        return [tag for tag in self.tags if query in tag]


if __name__ == "__main__":
    party = CoffeeParty(
        name="Ethiopia Yirgacheffe",
        country="Ethiopia",
        roast="Medium",
        roast_date=date(2024, 1, 15),
    )

    added = party.add_tag("Floral")
    print(f"Добавлен тег: {added}")
    print(f"Теги партии: {party.tags}")

    removed = party.remove_tag("Floral")
    print(f"Удалён тег: {removed}")
    print(f"Теги после удаления: {party.tags}")

    search_results = party.search_tags("fl")
    print(f"Результаты поиска 'fl': {search_results}")

    print(f"Содержит тег 'Floral': {party.has_tag('Floral')}")
