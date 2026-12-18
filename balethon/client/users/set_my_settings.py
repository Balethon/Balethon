import balethon


class SetMySettings:

    async def set_my_settings(
            self: "balethon.Client",
            can_join_groups: bool = None,
            has_topics_enabled: bool = None,
            allows_users_to_create_topics: bool = None
    ) -> bool:
        return await self.auto_execute("setMySettings", locals())
