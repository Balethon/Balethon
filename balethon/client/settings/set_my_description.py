import balethon


class SetMyDescription:

    async def set_my_description(
            self: "balethon.Client",
            description: str = None
    ) -> bool:
        return await self.auto_execute("setMyDescription", locals())
