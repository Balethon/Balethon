from ..structs import messaging_pb2 as _messaging_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class MagazineUpvotes(_message.Message):
    __slots__ = ("messages", "upvotes_limit")
    MESSAGES_FIELD_NUMBER: _ClassVar[int]
    UPVOTES_LIMIT_FIELD_NUMBER: _ClassVar[int]
    messages: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.HistoryMessageIdentifier]
    upvotes_limit: int
    def __init__(self, messages: _Optional[_Iterable[_Union[_messaging_pb2.HistoryMessageIdentifier, _Mapping]]] = ..., upvotes_limit: _Optional[int] = ...) -> None: ...
