import balethon
from ...objects import WalletBalance


class GetWalletBalance:

    async def get_wallet_balance(
            self: "balethon.Client",
            provider_token: str
    ) -> WalletBalance:
        return await self.auto_execute("getWalletBalance", locals())
