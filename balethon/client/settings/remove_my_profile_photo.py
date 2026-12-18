import balethon


class RemoveMyProfilePhoto:

    async def remove_my_profile_photo(
            self: "balethon.Client"
    ) -> bool:
        return await self.auto_execute("removeMyProfilePhoto", locals())
