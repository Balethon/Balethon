from ..structs import ketf_pb2 as _ketf_pb2
from ..structs import collections_pb2 as _collections_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SendInlineCallback(_message.Message):
    __slots__ = ("answer",)
    ANSWER_FIELD_NUMBER: _ClassVar[int]
    answer: _ketf_pb2.InlineCallbackAnswer
    def __init__(self, answer: _Optional[_Union[_ketf_pb2.InlineCallbackAnswer, _Mapping]] = ...) -> None: ...

class GetBotInfo(_message.Message):
    __slots__ = ("bot_info",)
    BOT_INFO_FIELD_NUMBER: _ClassVar[int]
    bot_info: _ketf_pb2.BotInfo
    def __init__(self, bot_info: _Optional[_Union[_ketf_pb2.BotInfo, _Mapping]] = ...) -> None: ...

class GetBotGroupPermissions(_message.Message):
    __slots__ = ("has_access_to_messages",)
    HAS_ACCESS_TO_MESSAGES_FIELD_NUMBER: _ClassVar[int]
    has_access_to_messages: bool
    def __init__(self, has_access_to_messages: bool = ...) -> None: ...

class GetBotWhiteList(_message.Message):
    __slots__ = ("list",)
    LIST_FIELD_NUMBER: _ClassVar[int]
    list: _collections_pb2.ArrayValue
    def __init__(self, list: _Optional[_Union[_collections_pb2.ArrayValue, _Mapping]] = ...) -> None: ...
