from typing import Union

import balethon
from ...objects import InviteLink


class CreateChatInviteLink:

    async def create_chat_invite_link(
            self: "balethon.Client",
            chat_id: Union[int, str]
    ) -> InviteLink:
        if self.is_userbot():
            result = await self.export_chat_invite_link(chat_id)
            return InviteLink(link=result)

        chat_id = await self.resolve_chat_id(chat_id)
        return await self.auto_execute("createChatInviteLink", locals())
