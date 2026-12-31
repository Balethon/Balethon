import balethon
from ...objects import DailyCashout


class SetDailyCashout:

    async def set_daily_cashout(
            self: "balethon.Client",
            provider_token: str,
            enabled: bool
    ) -> DailyCashout:
        return await self.auto_execute("setDailyCashout", locals())
