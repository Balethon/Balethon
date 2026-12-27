from typing import List, Union

import balethon
from ...objects import ChatMember
try:
    from balethon.proto import requests, structs
except ImportError:
    pass


class GetChatMembers:

    async def get_chat_members(
            self: "balethon.Client",
            chat_id: Union[int, str],
            limit: int = 200,
            next: bytes = None,
            excepted_permissions: bool = False,
            contacts: bool = False,
            query: str = None
    ) -> List[ChatMember]:
        chat_id = await self.resolve_chat_id(chat_id)
        response = await self.execute(requests.LoadMembers(
            group=structs.GroupOutPeer(group_id=chat_id.peer_id, access_hash=1),
            limit=limit,
            next=next,
            condition=structs.LoadMembersCondition(
                excepted_permissions=structs.BoolValue(value=excepted_permissions),
                contacts=structs.BoolValue(value=contacts),
                query=query
            )
        ))
        return [ChatMember.from_protobuf(member) for member in response.members]
