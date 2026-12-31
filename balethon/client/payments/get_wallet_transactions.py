import balethon
from ...objects import WalletTransactions


class GetWalletTransactions:

    async def get_wallet_transactions(
            self: "balethon.Client",
            provider_token: str,
            page_number: int = None,
            page_size: int = None,
            from_date: int = None,
            to_date: int = None
    ) -> WalletTransactions:
        return await self.auto_execute("getWalletTransactions", locals())
