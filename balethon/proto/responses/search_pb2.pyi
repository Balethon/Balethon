from ..structs import users_pb2 as _users_pb2
from ..structs import peers_pb2 as _peers_pb2
from ..structs import groups_pb2 as _groups_pb2
from ..structs import search_pb2 as _search_pb2
from ..structs import collections_pb2 as _collections_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SearchPeer(_message.Message):
    __slots__ = ("search_results", "users", "groups", "user_peers", "group_peers")
    SEARCH_RESULTS_FIELD_NUMBER: _ClassVar[int]
    USERS_FIELD_NUMBER: _ClassVar[int]
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    USER_PEERS_FIELD_NUMBER: _ClassVar[int]
    GROUP_PEERS_FIELD_NUMBER: _ClassVar[int]
    search_results: _containers.RepeatedCompositeFieldContainer[_search_pb2.PeerSearchResult]
    users: _containers.RepeatedCompositeFieldContainer[_users_pb2.User]
    groups: _containers.RepeatedCompositeFieldContainer[_groups_pb2.Group]
    user_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.UserOutPeer]
    group_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.GroupOutPeer]
    def __init__(self, search_results: _Optional[_Iterable[_Union[_search_pb2.PeerSearchResult, _Mapping]]] = ..., users: _Optional[_Iterable[_Union[_users_pb2.User, _Mapping]]] = ..., groups: _Optional[_Iterable[_Union[_groups_pb2.Group, _Mapping]]] = ..., user_peers: _Optional[_Iterable[_Union[_peers_pb2.UserOutPeer, _Mapping]]] = ..., group_peers: _Optional[_Iterable[_Union[_peers_pb2.GroupOutPeer, _Mapping]]] = ...) -> None: ...

class SearchMembers(_message.Message):
    __slots__ = ("users", "load_more_state")
    USERS_FIELD_NUMBER: _ClassVar[int]
    LOAD_MORE_STATE_FIELD_NUMBER: _ClassVar[int]
    users: _containers.RepeatedCompositeFieldContainer[_peers_pb2.UserOutPeer]
    load_more_state: _collections_pb2.BytesValue
    def __init__(self, users: _Optional[_Iterable[_Union[_peers_pb2.UserOutPeer, _Mapping]]] = ..., load_more_state: _Optional[_Union[_collections_pb2.BytesValue, _Mapping]] = ...) -> None: ...

class SearchMessages(_message.Message):
    __slots__ = ("search_results", "users", "groups", "load_more_state", "user_out_peers", "group_out_peers", "result_count")
    SEARCH_RESULTS_FIELD_NUMBER: _ClassVar[int]
    USERS_FIELD_NUMBER: _ClassVar[int]
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    LOAD_MORE_STATE_FIELD_NUMBER: _ClassVar[int]
    USER_OUT_PEERS_FIELD_NUMBER: _ClassVar[int]
    GROUP_OUT_PEERS_FIELD_NUMBER: _ClassVar[int]
    RESULT_COUNT_FIELD_NUMBER: _ClassVar[int]
    search_results: _containers.RepeatedCompositeFieldContainer[_search_pb2.MessageSearchItem]
    users: _containers.RepeatedCompositeFieldContainer[_users_pb2.User]
    groups: _containers.RepeatedCompositeFieldContainer[_groups_pb2.Group]
    load_more_state: _collections_pb2.BytesValue
    user_out_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.UserOutPeer]
    group_out_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.GroupOutPeer]
    result_count: int
    def __init__(self, search_results: _Optional[_Iterable[_Union[_search_pb2.MessageSearchItem, _Mapping]]] = ..., users: _Optional[_Iterable[_Union[_users_pb2.User, _Mapping]]] = ..., groups: _Optional[_Iterable[_Union[_groups_pb2.Group, _Mapping]]] = ..., load_more_state: _Optional[_Union[_collections_pb2.BytesValue, _Mapping]] = ..., user_out_peers: _Optional[_Iterable[_Union[_peers_pb2.UserOutPeer, _Mapping]]] = ..., group_out_peers: _Optional[_Iterable[_Union[_peers_pb2.GroupOutPeer, _Mapping]]] = ..., result_count: _Optional[int] = ...) -> None: ...
