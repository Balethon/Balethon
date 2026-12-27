from ..structs import peers_pb2 as _peers_pb2
from ..structs import messaging_pb2 as _messaging_pb2
from .. import enums_pb2 as _enums_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class GetMessageViews(_message.Message):
    __slots__ = ("peer", "mids", "increment", "correct_mids", "source")
    PEER_FIELD_NUMBER: _ClassVar[int]
    MIDS_FIELD_NUMBER: _ClassVar[int]
    INCREMENT_FIELD_NUMBER: _ClassVar[int]
    CORRECT_MIDS_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.Peer
    mids: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.MessageId]
    increment: bool
    correct_mids: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.MessageId]
    source: _enums_pb2.ReactionsSource
    def __init__(self, peer: _Optional[_Union[_peers_pb2.Peer, _Mapping]] = ..., mids: _Optional[_Iterable[_Union[_messaging_pb2.MessageId, _Mapping]]] = ..., increment: bool = ..., correct_mids: _Optional[_Iterable[_Union[_messaging_pb2.MessageId, _Mapping]]] = ..., source: _Optional[_Union[_enums_pb2.ReactionsSource, str]] = ...) -> None: ...

class MessageSetReaction(_message.Message):
    __slots__ = ("peer", "rid", "code", "date", "source", "topic_id")
    PEER_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    CODE_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    TOPIC_ID_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.Peer
    rid: int
    code: str
    date: int
    source: _enums_pb2.ReactionsSource
    topic_id: _messaging_pb2.MessageId
    def __init__(self, peer: _Optional[_Union[_peers_pb2.Peer, _Mapping]] = ..., rid: _Optional[int] = ..., code: _Optional[str] = ..., date: _Optional[int] = ..., source: _Optional[_Union[_enums_pb2.ReactionsSource, str]] = ..., topic_id: _Optional[_Union[_messaging_pb2.MessageId, _Mapping]] = ...) -> None: ...

class MessageRemoveReaction(_message.Message):
    __slots__ = ("peer", "rid", "code", "date", "source")
    PEER_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    CODE_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.Peer
    rid: int
    code: str
    date: int
    source: _enums_pb2.ReactionsSource
    def __init__(self, peer: _Optional[_Union[_peers_pb2.Peer, _Mapping]] = ..., rid: _Optional[int] = ..., code: _Optional[str] = ..., date: _Optional[int] = ..., source: _Optional[_Union[_enums_pb2.ReactionsSource, str]] = ...) -> None: ...

class MessageReactionsRead(_message.Message):
    __slots__ = ("peer", "message_id", "topic_id")
    PEER_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    TOPIC_ID_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.Peer
    message_id: _messaging_pb2.MessageId
    topic_id: _messaging_pb2.MessageId
    def __init__(self, peer: _Optional[_Union[_peers_pb2.Peer, _Mapping]] = ..., message_id: _Optional[_Union[_messaging_pb2.MessageId, _Mapping]] = ..., topic_id: _Optional[_Union[_messaging_pb2.MessageId, _Mapping]] = ...) -> None: ...

class GetMessageReactionsList(_message.Message):
    __slots__ = ("peer", "rid", "date", "code", "page", "limit")
    PEER_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    CODE_FIELD_NUMBER: _ClassVar[int]
    PAGE_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.Peer
    rid: int
    date: int
    code: str
    page: int
    limit: int
    def __init__(self, peer: _Optional[_Union[_peers_pb2.Peer, _Mapping]] = ..., rid: _Optional[int] = ..., date: _Optional[int] = ..., code: _Optional[str] = ..., page: _Optional[int] = ..., limit: _Optional[int] = ...) -> None: ...

class GetMessagesReactions(_message.Message):
    __slots__ = ("peer", "mids", "origin_peer", "origin_mids", "source")
    PEER_FIELD_NUMBER: _ClassVar[int]
    MIDS_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_PEER_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_MIDS_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.Peer
    mids: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.MessageId]
    origin_peer: _peers_pb2.Peer
    origin_mids: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.MessageId]
    source: _enums_pb2.ReactionsSource
    def __init__(self, peer: _Optional[_Union[_peers_pb2.Peer, _Mapping]] = ..., mids: _Optional[_Iterable[_Union[_messaging_pb2.MessageId, _Mapping]]] = ..., origin_peer: _Optional[_Union[_peers_pb2.Peer, _Mapping]] = ..., origin_mids: _Optional[_Iterable[_Union[_messaging_pb2.MessageId, _Mapping]]] = ..., source: _Optional[_Union[_enums_pb2.ReactionsSource, str]] = ...) -> None: ...

class LoadReactions(_message.Message):
    __slots__ = ("peer", "mids", "ignore_count_views")
    PEER_FIELD_NUMBER: _ClassVar[int]
    MIDS_FIELD_NUMBER: _ClassVar[int]
    IGNORE_COUNT_VIEWS_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.Peer
    mids: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.MessageId]
    ignore_count_views: bool
    def __init__(self, peer: _Optional[_Union[_peers_pb2.Peer, _Mapping]] = ..., mids: _Optional[_Iterable[_Union[_messaging_pb2.MessageId, _Mapping]]] = ..., ignore_count_views: bool = ...) -> None: ...

class GetShowReactionFlag(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class EnableShowReactionFlag(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...
