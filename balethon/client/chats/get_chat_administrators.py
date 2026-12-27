from typing import Union, List

import balethon
from ...objects import ChatMember
from ...enums import ChatMemberStatus


class GetChatAdministrators:

    async def get_chat_administrators(
            self: "balethon.Client",
            chat_id: Union[int, str]
    ) -> List[ChatMember]:
        if self.is_userbot():
            result = await self.get_chat_members(chat_id)
            return list(filter(
                lambda member: member.status in (ChatMemberStatus.ADMINISTRATOR, ChatMemberStatus.CREATOR),
                result
            ))

        chat_id = await self.resolve_chat_id(chat_id)
        return await self.auto_execute("getChatAdministrators", locals())
