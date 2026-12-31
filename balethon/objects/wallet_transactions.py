from typing import List

from . import Object
from .wallet_transaction import WalletTransaction


class WalletTransactions(Object):

    def __init__(
            self,
            records: List[WalletTransaction] = None,
            **kwargs
    ):
        super().__init__(**kwargs)
        self.records: List[WalletTransaction] = records
