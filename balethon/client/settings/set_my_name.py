import balethon


class SetMyName:

    async def set_my_name(
            self: "balethon.Client",
            name: str
    ) -> bool:
        return await self.auto_execute("setMyName", locals())
