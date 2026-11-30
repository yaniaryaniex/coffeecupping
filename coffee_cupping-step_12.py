# === Stage 12: Поиск по нескольким словам ===
# Project: CoffeeCupping
from collections import Counter


def parse_query(text):
    """Разбирает строку запроса на искомые слова и исключения.

    Слова до префикса «-» включаются в поиск, слова после
    исключаются из результата. Возвращает два списка строк.
    """
    terms = []
    exclusions = []
    for token in text.split():
        if token.startswith("-"):
            word = token[1:]
            if word:
                exclusions.append(word)
        elif token:
            terms.append(token)
    return terms, exclusions


def match_party(party, terms, exclusions):
    """Проверяет, что партия подходит под запрос.

    Партия считается подходящей, если содержит все искомые слова
    и не содержит ни одного из исключений. Поиск слов выполняется
    без учёта регистра.
    """
    haystack = " ".join(
        [party.name, party.country, party.roast, party.roast_date]
    ).lower()

    if any(word in haystack for word in exclusions):
        return False

    return all(word in haystack for word in terms)


def search_parties(parties, query=""):
    """Возвращает партии, подходящие под запрос, в исходном порядке."""
    terms, exclusions = parse_query(query)
    if not terms and not exclusions:
        return list(parties)
    return [party for party in parties if match_party(party, terms, exclusions)]


class Party:
    def __init__(self, name, country, roast, roast_date):
        self.name = name
        self.country = country
        self.roast = roast
        self.roast_date = roast_date


if __name__ == "__main__":
    demo = [
        Party("Ethiopia Yirgacheffe", "Ethiopia", "Light", "2024-01-05"),
        Party("Colombia Huila", "Colombia", "Medium", "2024-02-10"),
        Party("Kenya AA", "Kenya", "Medium", "2024-03-01"),
        Party("Guatemala Antigua", "Guatemala", "Dark", "2024-03-20"),
    ]

    print("--- все партии ---")
    for party in search_parties(demo):
        print(f"{party.name} | {party.country} | {party.roast}")

    print("\n--- поиск: etio ---")
    for party in search_parties(demo, "etio"):
        print(f"{party.name} | {party.country} | {party.roast}")

    print("\n--- поиск: medium -dark ---")
    for party in search_parties(demo, "medium -dark"):
        print(f"{party.name} | {party.country} | {party.roast}")
