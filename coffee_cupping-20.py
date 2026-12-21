# === Stage 20: Статусы записей ===
# Project: CoffeeCupping
from enum import Enum


class CoffeeBatchStatus(Enum):
    """Статусы жизненного цикла партии кофе."""
    RAW = "сырой"
    ROASTED = "обжарен"
    CUPPED = "дегустирован"
    ON_SALE = "в продаже"
    SOLD_OUT = "продан"
    DISCARDED = "отбракован"


TRANSITIONS = {
    CoffeeBatchStatus.RAW: {CoffeeBatchStatus.ROASTED},
    CoffeeBatchStatus.ROASTED: {CoffeeBatchStatus.CUPPED},
    CoffeeBatchStatus.CUPPED: {CoffeeBatchStatus.ON_SALE, CoffeeBatchStatus.DISCARDED},
    CoffeeBatchStatus.ON_SALE: {CoffeeBatchStatus.SOLD_OUT},
    CoffeeBatchStatus.SOLD_OUT: set(),
    CoffeeBatchStatus.DISCARDED: set(),
}


def can_transition(from_status, to_status):
    """Проверяет, допустим ли переход из одного статуса в другой."""
    return to_status in TRANSITIONS.get(from_status, set())


def valid_transitions(from_status):
    """Возвращает множество допустимых следующих статусов."""
    return TRANSITIONS.get(from_status, set())
