from ..structs import messaging_pb2 as _messaging_pb2
from ..structs import collections_pb2 as _collections_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class UpvotePost(_message.Message):
    __slots__ = ("message", "album_id")
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    ALBUM_ID_FIELD_NUMBER: _ClassVar[int]
    message: _messaging_pb2.HistoryMessageIdentifier
    album_id: _collections_pb2.Int64Value
    def __init__(self, message: _Optional[_Union[_messaging_pb2.HistoryMessageIdentifier, _Mapping]] = ..., album_id: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ...) -> None: ...

class RevokeUpvotedPost(_message.Message):
    __slots__ = ("message", "album_id")
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    ALBUM_ID_FIELD_NUMBER: _ClassVar[int]
    message: _messaging_pb2.HistoryMessageIdentifier
    album_id: _collections_pb2.Int64Value
    def __init__(self, message: _Optional[_Union[_messaging_pb2.HistoryMessageIdentifier, _Mapping]] = ..., album_id: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ...) -> None: ...

class GetMessageUpvoters(_message.Message):
    __slots__ = ("load_more_state", "message")
    LOAD_MORE_STATE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    load_more_state: _collections_pb2.BytesValue
    message: _messaging_pb2.HistoryMessageIdentifier
    def __init__(self, load_more_state: _Optional[_Union[_collections_pb2.BytesValue, _Mapping]] = ..., message: _Optional[_Union[_messaging_pb2.HistoryMessageIdentifier, _Mapping]] = ...) -> None: ...

class GetMyUpvotes(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...
