from ..structs import users_pb2 as _users_pb2
from ..structs import peers_pb2 as _peers_pb2
from ..structs import groups_pb2 as _groups_pb2
from ..structs import files_pb2 as _files_pb2
from .. import enums_pb2 as _enums_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class LoadAvatars(_message.Message):
    __slots__ = ("avatars",)
    AVATARS_FIELD_NUMBER: _ClassVar[int]
    avatars: _files_pb2.Avatars
    def __init__(self, avatars: _Optional[_Union[_files_pb2.Avatars, _Mapping]] = ...) -> None: ...

class LoadUsers(_message.Message):
    __slots__ = ("users",)
    USERS_FIELD_NUMBER: _ClassVar[int]
    users: _containers.RepeatedCompositeFieldContainer[_users_pb2.User]
    def __init__(self, users: _Optional[_Iterable[_Union[_users_pb2.User, _Mapping]]] = ...) -> None: ...

class LoadFullUsers(_message.Message):
    __slots__ = ("full_users",)
    FULL_USERS_FIELD_NUMBER: _ClassVar[int]
    full_users: _containers.RepeatedCompositeFieldContainer[_users_pb2.FullUserLegacy]
    def __init__(self, full_users: _Optional[_Iterable[_Union[_users_pb2.FullUserLegacy, _Mapping]]] = ...) -> None: ...

class GetFullUser(_message.Message):
    __slots__ = ("full_user",)
    FULL_USER_FIELD_NUMBER: _ClassVar[int]
    full_user: _users_pb2.FullUser
    def __init__(self, full_user: _Optional[_Union[_users_pb2.FullUser, _Mapping]] = ...) -> None: ...

class SearchContacts(_message.Message):
    __slots__ = ("users", "user_peers", "groups", "group_peers")
    USERS_FIELD_NUMBER: _ClassVar[int]
    USER_PEERS_FIELD_NUMBER: _ClassVar[int]
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    GROUP_PEERS_FIELD_NUMBER: _ClassVar[int]
    users: _containers.RepeatedCompositeFieldContainer[_users_pb2.User]
    user_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.UserOutPeer]
    groups: _containers.RepeatedCompositeFieldContainer[_groups_pb2.Group]
    group_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.GroupOutPeer]
    def __init__(self, users: _Optional[_Iterable[_Union[_users_pb2.User, _Mapping]]] = ..., user_peers: _Optional[_Iterable[_Union[_peers_pb2.UserOutPeer, _Mapping]]] = ..., groups: _Optional[_Iterable[_Union[_groups_pb2.Group, _Mapping]]] = ..., group_peers: _Optional[_Iterable[_Union[_peers_pb2.GroupOutPeer, _Mapping]]] = ...) -> None: ...

class ImportContacts(_message.Message):
    __slots__ = ("users", "seq", "state", "user_peers")
    USERS_FIELD_NUMBER: _ClassVar[int]
    SEQ_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    USER_PEERS_FIELD_NUMBER: _ClassVar[int]
    users: _containers.RepeatedCompositeFieldContainer[_users_pb2.User]
    seq: int
    state: bytes
    user_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.UserOutPeer]
    def __init__(self, users: _Optional[_Iterable[_Union[_users_pb2.User, _Mapping]]] = ..., seq: _Optional[int] = ..., state: _Optional[bytes] = ..., user_peers: _Optional[_Iterable[_Union[_peers_pb2.UserOutPeer, _Mapping]]] = ...) -> None: ...

class GetContacts(_message.Message):
    __slots__ = ("users", "is_not_changed", "user_peers")
    USERS_FIELD_NUMBER: _ClassVar[int]
    IS_NOT_CHANGED_FIELD_NUMBER: _ClassVar[int]
    USER_PEERS_FIELD_NUMBER: _ClassVar[int]
    users: _containers.RepeatedCompositeFieldContainer[_users_pb2.User]
    is_not_changed: bool
    user_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.UserOutPeer]
    def __init__(self, users: _Optional[_Iterable[_Union[_users_pb2.User, _Mapping]]] = ..., is_not_changed: bool = ..., user_peers: _Optional[_Iterable[_Union[_peers_pb2.UserOutPeer, _Mapping]]] = ...) -> None: ...

class LoadBlockedUsers(_message.Message):
    __slots__ = ("user_peers",)
    USER_PEERS_FIELD_NUMBER: _ClassVar[int]
    user_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.UserOutPeer]
    def __init__(self, user_peers: _Optional[_Iterable[_Union[_peers_pb2.UserOutPeer, _Mapping]]] = ...) -> None: ...

class GetUserFullPrivacy(_message.Message):
    __slots__ = ("privacy",)
    PRIVACY_FIELD_NUMBER: _ClassVar[int]
    privacy: _users_pb2.Privacy
    def __init__(self, privacy: _Optional[_Union[_users_pb2.Privacy, _Mapping]] = ...) -> None: ...

class GetUserPrivacyStatus(_message.Message):
    __slots__ = ("status",)
    STATUS_FIELD_NUMBER: _ClassVar[int]
    status: _enums_pb2.PrivacyStatus
    def __init__(self, status: _Optional[_Union[_enums_pb2.PrivacyStatus, str]] = ...) -> None: ...

class GetUsersDefaultCardNumber(_message.Message):
    __slots__ = ("default_card_no",)
    DEFAULT_CARD_NO_FIELD_NUMBER: _ClassVar[int]
    default_card_no: _containers.RepeatedCompositeFieldContainer[_users_pb2.UserCardNo]
    def __init__(self, default_card_no: _Optional[_Iterable[_Union[_users_pb2.UserCardNo, _Mapping]]] = ...) -> None: ...
