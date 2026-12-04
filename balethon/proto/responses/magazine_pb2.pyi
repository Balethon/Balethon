from ..structs import magazine_pb2 as _magazine_pb2
from ..structs import collections_pb2 as _collections_pb2
from ..structs import peers_pb2 as _peers_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class UpvotePost(_message.Message):
    __slots__ = ("upvotes",)
    UPVOTES_FIELD_NUMBER: _ClassVar[int]
    upvotes: _magazine_pb2.MagazineUpvotes
    def __init__(self, upvotes: _Optional[_Union[_magazine_pb2.MagazineUpvotes, _Mapping]] = ...) -> None: ...

class RevokeUpvotedPost(_message.Message):
    __slots__ = ("upvotes",)
    UPVOTES_FIELD_NUMBER: _ClassVar[int]
    upvotes: _magazine_pb2.MagazineUpvotes
    def __init__(self, upvotes: _Optional[_Union[_magazine_pb2.MagazineUpvotes, _Mapping]] = ...) -> None: ...

class ResponseGetMessageUpvoters(_message.Message):
    __slots__ = ("load_more_state", "users")
    LOAD_MORE_STATE_FIELD_NUMBER: _ClassVar[int]
    USERS_FIELD_NUMBER: _ClassVar[int]
    load_more_state: _collections_pb2.BytesValue
    users: _containers.RepeatedCompositeFieldContainer[_peers_pb2.UserOutPeer]
    def __init__(self, load_more_state: _Optional[_Union[_collections_pb2.BytesValue, _Mapping]] = ..., users: _Optional[_Iterable[_Union[_peers_pb2.UserOutPeer, _Mapping]]] = ...) -> None: ...

class GetMyUpvotes(_message.Message):
    __slots__ = ("upvotes",)
    UPVOTES_FIELD_NUMBER: _ClassVar[int]
    upvotes: _magazine_pb2.MagazineUpvotes
    def __init__(self, upvotes: _Optional[_Union[_magazine_pb2.MagazineUpvotes, _Mapping]] = ...) -> None: ...
