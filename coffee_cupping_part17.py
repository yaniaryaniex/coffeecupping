# === Stage 17: Поиск дубликатов ===
# Project: CoffeeCupping
def normalize_field(value):
    if value is None:
        return ""
    if isinstance(value, (int, float)):
        return str(value)
    text = str(value).strip()
    if text == "":
        return ""
    return text.replace(" ", "").lower()


def normalize_party(party):
    name = normalize_field(party.get("name"))
    country = normalize_field(party.get("country"))
    roast = normalize_field(party.get("roast"))
    date = normalize_field(party.get("date"))

    if name == "" and country == "" and roast == "" and date == "":
        return None

    return {
        "name": name,
        "country": country,
        "roast": roast,
        "date": date,
    }


def build_party_keys(party):
    normalized = normalize_party(party)
    if normalized is None:
        return None
    return (
        normalized["name"],
        normalized["country"],
        normalized["roast"],
        normalized["date"],
    )


def normalize_party_key(party_key):
    if party_key is None:
        return None
    return (
        normalize_field(party_key.get("name")),
        normalize_field(party_key.get("country")),
        normalize_field(party_key.get("roast")),
        normalize_field(party_key.get("date")),
    )


def normalize_party_keys(party_keys):
    if not isinstance(party_keys, dict):
        return None
    return {
        key: normalize_party_key(value)
        for key, value in party_keys.items()
        if value is not None
    }


def find_duplicate_parties(party_keys):
    normalized = normalize_party_keys(party_keys)
    if normalized is None:
        return None

    groups = {}
    for key, normalized_key in normalized.items():
        if normalized_key is None:
            continue
        groups.setdefault(normalized_key, []).append(key)

    duplicates = {key: keys for key, keys in groups.items() if len(keys) > 1}
    return duplicates


def find_duplicate_parties_from_parties(party_fields):
    if not isinstance(party_fields, list):
        return None

    normalized = {
        field: normalize_party(field)
        for field in party_fields
        if isinstance(field, dict)
    }

    if normalized is None:
        return None

    groups = {}
    for key, normalized_key in normalized.items():
        if normalized_key is None:
            continue
        groups.setdefault(normalized_key, []).append(key)

    duplicates = {key: keys for key, keys in groups.items() if len(keys) > 1}
    return duplicates
