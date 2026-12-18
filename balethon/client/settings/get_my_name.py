import balethon
from ...objects import BotName


class GetMyName:

    async def get_my_name(
            self: "balethon.Client"
    ) -> BotName:
        return await self.auto_execute("getMyName", locals())
