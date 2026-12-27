# === Stage 22: История изменений ===
# Project: CoffeeCupping
class CoffeeBatch:
    def __init__(self, name, country, roast, date):
        self.name = name
        self.country = country
        self.roast = roast
        self.date = date
        self.changelog = []

    def log_change(self, message):
        self.changelog.append((date.today(), message))

    def get_changelog(self):
        return self.changelog
