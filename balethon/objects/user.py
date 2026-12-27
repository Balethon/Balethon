from typing import Union

from . import Object
from ..states import StateMachine
from ..sync_support import add_sync_support_to_object


@add_sync_support_to_object
class User(Object):

    @classmethod
    def from_protobuf(cls, id: int):
        return cls(id=id)

    def __init__(
            self,
            id: Union[int, str] = None,
            username: str = None,
            first_name: str = None,
            last_name: str = None,
            language_code: str = None,
            is_bot: bool = None,
            has_main_web_app: bool = None,
            has_topics_enabled: bool = None,
            allows_users_to_create_topics: bool = None,
            can_join_groups: bool = None,
            **kwargs
    ):
        super().__init__(**kwargs)
        self.id: int = id
        self.username: str = username
        self.first_name: str = first_name
        self.last_name: str = last_name
        self.language_code: str = language_code
        self.is_bot: bool = is_bot
        self.has_main_web_app: bool = has_main_web_app
        self.has_topics_enabled: bool = has_topics_enabled
        self.allows_users_to_create_topics: bool = allows_users_to_create_topics
        self.can_join_groups: bool = can_join_groups

    def mention(self, text=None):
        text = text or self.full_name
        return f"[{text}](uid:{self.id})"

    @property
    def link(self):
        if self.username:
            return f"{self.client.http_connection.short_url}/{self.username}"

    @property
    def full_name(self):
        if self.first_name and self.last_name:
            return f"{self.first_name} {self.last_name}"
        if self.first_name:
            return self.first_name
        return ""

    def set_state(self, state):
        StateMachine.global_state_machine[self.id] = state

    def get_state(self):
        return StateMachine.global_state_machine[self.id]

    def del_state(self):
        del StateMachine.global_state_machine[self.id]

    async def invite(self, chat_id: Union[int, str]):
        return await self.client.invite_user(chat_id, self.id)
