from ..structs import poll_pb2 as _poll_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Vote(_message.Message):
    __slots__ = ("poll_result",)
    POLL_RESULT_FIELD_NUMBER: _ClassVar[int]
    poll_result: _poll_pb2.PollResult
    def __init__(self, poll_result: _Optional[_Union[_poll_pb2.PollResult, _Mapping]] = ...) -> None: ...

class CreatePoll(_message.Message):
    __slots__ = ("poll_id",)
    POLL_ID_FIELD_NUMBER: _ClassVar[int]
    poll_id: int
    def __init__(self, poll_id: _Optional[int] = ...) -> None: ...

class GetFullPollResult(_message.Message):
    __slots__ = ("full_poll_result",)
    FULL_POLL_RESULT_FIELD_NUMBER: _ClassVar[int]
    full_poll_result: _containers.RepeatedCompositeFieldContainer[_poll_pb2.FullOptionResult]
    def __init__(self, full_poll_result: _Optional[_Iterable[_Union[_poll_pb2.FullOptionResult, _Mapping]]] = ...) -> None: ...

class GetPollResults(_message.Message):
    __slots__ = ("poll_results",)
    POLL_RESULTS_FIELD_NUMBER: _ClassVar[int]
    poll_results: _containers.RepeatedCompositeFieldContainer[_poll_pb2.PollResult]
    def __init__(self, poll_results: _Optional[_Iterable[_Union[_poll_pb2.PollResult, _Mapping]]] = ...) -> None: ...
