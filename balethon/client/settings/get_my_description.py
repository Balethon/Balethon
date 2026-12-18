import balethon
from ...objects import BotDescription


class GetMyDescription:

    async def get_my_description(
            self: "balethon.Client"
    ) -> BotDescription:
        return await self.auto_execute("getMyDescription", locals())
