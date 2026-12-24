# === Stage 21: Смена статуса ===
# Project: CoffeeCupping
import datetime


class BatchStatusTransitionError(Exception):
    """Ошибка недопустимого перехода статуса партии."""


class BatchStatus:
    """Управляет переходами статуса партии с проверкой допустимости."""

    AVAILABLE = ("на обжарке", "обжарена", "в дегустации", "дегустирована")

    TRANSITIONS = {
        "на обжарке": ("обжарена"),
        "обжарена": ("в дегустации"),
        "в дегустации": ("дегустирована"),
    }

    def __init__(self, current_status, reason=None):
        self.current_status = current_status
        self.reason = reason

    def change(self, new_status, reason=None):
        if new_status not in self.AVAILABLE:
            raise BatchStatusTransitionError(
                f"Недопустимый статус: {new_status!r}"
            )
        if new_status not in self.TRANSITIONS.get(self.current_status, []):
            raise BatchStatusTransitionError(
                f"Недопустимый переход из статуса {self.current_status!r} "
                f"в статус {new_status!r}"
            )
        self.current_status = new_status
        self.reason = reason

    def __repr__(self):
        return (
            f"BatchStatus(current_status={self.current_status!r}, "
            f"reason={self.reason!r})"
        )
