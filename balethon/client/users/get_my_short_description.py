import balethon
from ...objects import BotShortDescription


class GetMyShortDescription:

    async def get_my_short_description(
            self: "balethon.Client"
    ) -> BotShortDescription:
        return await self.auto_execute("getMyShortDescription", locals())
