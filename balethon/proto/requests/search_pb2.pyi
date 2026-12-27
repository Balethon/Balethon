from ..structs import search_pb2 as _search_pb2
from ..structs import peers_pb2 as _peers_pb2
from ..structs import collections_pb2 as _collections_pb2
from .. import enums_pb2 as _enums_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SearchPeer(_message.Message):
    __slots__ = ("query", "optimizations")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    OPTIMIZATIONS_FIELD_NUMBER: _ClassVar[int]
    query: _containers.RepeatedCompositeFieldContainer[_search_pb2.SearchCondition]
    optimizations: _containers.RepeatedScalarFieldContainer[_enums_pb2.UpdateOptimization]
    def __init__(self, query: _Optional[_Iterable[_Union[_search_pb2.SearchCondition, _Mapping]]] = ..., optimizations: _Optional[_Iterable[_Union[_enums_pb2.UpdateOptimization, str]]] = ...) -> None: ...

class SearchMembers(_message.Message):
    __slots__ = ("query", "ex_peer", "load_more_state", "users")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    EX_PEER_FIELD_NUMBER: _ClassVar[int]
    LOAD_MORE_STATE_FIELD_NUMBER: _ClassVar[int]
    USERS_FIELD_NUMBER: _ClassVar[int]
    query: _search_pb2.SearchPieceText
    ex_peer: _peers_pb2.ExPeer
    load_more_state: _collections_pb2.BytesValue
    users: _containers.RepeatedCompositeFieldContainer[_peers_pb2.UserOutPeer]
    def __init__(self, query: _Optional[_Union[_search_pb2.SearchPieceText, _Mapping]] = ..., ex_peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ..., load_more_state: _Optional[_Union[_collections_pb2.BytesValue, _Mapping]] = ..., users: _Optional[_Iterable[_Union[_peers_pb2.UserOutPeer, _Mapping]]] = ...) -> None: ...

class SearchMessages(_message.Message):
    __slots__ = ("query", "optimizations")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    OPTIMIZATIONS_FIELD_NUMBER: _ClassVar[int]
    query: _search_pb2.SearchCondition
    optimizations: _containers.RepeatedScalarFieldContainer[_enums_pb2.UpdateOptimization]
    def __init__(self, query: _Optional[_Union[_search_pb2.SearchCondition, _Mapping]] = ..., optimizations: _Optional[_Iterable[_Union[_enums_pb2.UpdateOptimization, str]]] = ...) -> None: ...
