from ..structs import peers_pb2 as _peers_pb2
from ..structs import messaging_pb2 as _messaging_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Vote(_message.Message):
    __slots__ = ("poll_id", "is_retract", "vote_at", "option_ids")
    POLL_ID_FIELD_NUMBER: _ClassVar[int]
    IS_RETRACT_FIELD_NUMBER: _ClassVar[int]
    VOTE_AT_FIELD_NUMBER: _ClassVar[int]
    OPTION_IDS_FIELD_NUMBER: _ClassVar[int]
    poll_id: int
    is_retract: bool
    vote_at: int
    option_ids: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, poll_id: _Optional[int] = ..., is_retract: bool = ..., vote_at: _Optional[int] = ..., option_ids: _Optional[_Iterable[int]] = ...) -> None: ...

class CreatePoll(_message.Message):
    __slots__ = ("poll_message", "create_at", "ex_peer")
    POLL_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    CREATE_AT_FIELD_NUMBER: _ClassVar[int]
    EX_PEER_FIELD_NUMBER: _ClassVar[int]
    poll_message: _messaging_pb2.PollMessage
    create_at: int
    ex_peer: _peers_pb2.ExPeer
    def __init__(self, poll_message: _Optional[_Union[_messaging_pb2.PollMessage, _Mapping]] = ..., create_at: _Optional[int] = ..., ex_peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ...) -> None: ...

class GetFullPollResult(_message.Message):
    __slots__ = ("poll_id",)
    POLL_ID_FIELD_NUMBER: _ClassVar[int]
    poll_id: int
    def __init__(self, poll_id: _Optional[int] = ...) -> None: ...

class GetPollResults(_message.Message):
    __slots__ = ("poll_ids",)
    POLL_IDS_FIELD_NUMBER: _ClassVar[int]
    poll_ids: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, poll_ids: _Optional[_Iterable[int]] = ...) -> None: ...

class ClosePoll(_message.Message):
    __slots__ = ("poll_id",)
    POLL_ID_FIELD_NUMBER: _ClassVar[int]
    poll_id: int
    def __init__(self, poll_id: _Optional[int] = ...) -> None: ...
