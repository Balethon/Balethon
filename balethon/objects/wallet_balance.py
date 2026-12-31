from . import Object


class WalletBalance(Object):

    def __init__(
            self,
            balance: int = None,
            currency: str = None,
            iban: str = None,
            daily_cashout_enabled: bool = None,
            **kwargs
    ):
        super().__init__(**kwargs)
        self.balance: int = balance
        self.currency: str = currency
        self.iban: str = iban
        self.daily_cashout_enabled: bool = daily_cashout_enabled
