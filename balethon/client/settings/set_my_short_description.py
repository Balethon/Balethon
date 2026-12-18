import balethon


class SetMyShortDescription:

    async def set_my_short_description(
            self: "balethon.Client",
            short_description: str = None
    ) -> bool:
        return await self.auto_execute("setMyShortDescription", locals())
