from . import Object
from balethon import enums


class Transaction(Object):
    attribute_names = [
        ("user_id", "userID"),
        ("created_at", "createdAt"),
    ]

    def __init__(
            self,
            id: str = None,
            status: "enums.TransactionStatus" = None,
            user_id: int = None,
            amount: int = None,
            created_at: int = None,
            provider_payment_charge_id: str = None,
            **kwargs
    ):
        super().__init__(**kwargs)
        self.id: str = id
        self.status: "enums.TransactionStatus" = status
        self.user_id: int = user_id
        self.amount: int = amount
        self.created_at: int = created_at
        self.provider_payment_charge_id: str = provider_payment_charge_id
