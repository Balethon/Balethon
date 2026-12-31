from . import Object


class WalletTransaction(Object):
    attribute_names = [
        ("credit_debit", "creditDebit"),
    ]

    def __init__(
            self,
            amount: int = None,
            transaction_type: int = None,
            date: int = None,
            credit_debit: int = None,
            approval_code: int = None,
            **kwargs
    ):
        super().__init__(**kwargs)
        self.amount: int = amount
        self.transaction_type: int = transaction_type
        self.date: int = date
        self.credit_debit: int = credit_debit
        self.approval_code: int = approval_code
