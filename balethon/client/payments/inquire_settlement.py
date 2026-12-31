import balethon
from ...objects import WalletSettlement


class InquireSettlement:

    async def inquire_settlement(
            self: "balethon.Client",
            provider_token: str,
            request_id: str
    ) -> WalletSettlement:
        return await self.auto_execute("inquireSettlement", locals())
