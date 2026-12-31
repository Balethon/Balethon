from enum import auto

from .name_enum import NameEnum


class SettlementStatus(NameEnum):
    PENDING = auto()
    SETTLED = auto()
    FAILED = auto()
