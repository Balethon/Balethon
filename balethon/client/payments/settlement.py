import balethon
from ...objects import WalletSettlement


class Settlement:

    async def settlement(
            self: "balethon.Client",
            provider_token: str,
            request_id: str
    ) -> WalletSettlement:
        return await self.auto_execute("settlement", locals())
