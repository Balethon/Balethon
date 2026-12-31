from . import Object
from balethon import enums


class WalletSettlement(Object):

    def __init__(
            self,
            status: "enums.SettlementStatus" = None,
            reference_id: str = None,
            amount: int = None,
            fee_amount: int = None,
            currency: str = None,
            iban: str = None,
            created_at_unix_ms: int = None,
            **kwargs
    ):
        super().__init__(**kwargs)
        self.status: "enums.SettlementStatus" = status
        self.reference_id: str = reference_id
        self.amount: int = amount
        self.fee_amount: int = fee_amount
        self.currency: str = currency
        self.iban: str = iban
        self.created_at_unix_ms: int = created_at_unix_ms
