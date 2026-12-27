from ..structs import peers_pb2 as _peers_pb2
from ..structs import files_pb2 as _files_pb2
from ..structs import collections_pb2 as _collections_pb2
from ..structs import groups_pb2 as _groups_pb2
from ..structs import messaging_pb2 as _messaging_pb2
from .. import enums_pb2 as _enums_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class JoinGroup(_message.Message):
    __slots__ = ("token", "optimizations")
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    OPTIMIZATIONS_FIELD_NUMBER: _ClassVar[int]
    token: str
    optimizations: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, token: _Optional[str] = ..., optimizations: _Optional[_Iterable[int]] = ...) -> None: ...

class JoinPublicGroup(_message.Message):
    __slots__ = ("peer", "optimizations")
    PEER_FIELD_NUMBER: _ClassVar[int]
    OPTIMIZATIONS_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.Peer
    optimizations: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, peer: _Optional[_Union[_peers_pb2.Peer, _Mapping]] = ..., optimizations: _Optional[_Iterable[int]] = ...) -> None: ...

class LeaveGroup(_message.Message):
    __slots__ = ("group_peer", "rid", "optimizations", "make_orphan")
    GROUP_PEER_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    OPTIMIZATIONS_FIELD_NUMBER: _ClassVar[int]
    MAKE_ORPHAN_FIELD_NUMBER: _ClassVar[int]
    group_peer: _peers_pb2.GroupOutPeer
    rid: int
    optimizations: _containers.RepeatedScalarFieldContainer[int]
    make_orphan: bool
    def __init__(self, group_peer: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ..., rid: _Optional[int] = ..., optimizations: _Optional[_Iterable[int]] = ..., make_orphan: bool = ...) -> None: ...

class GetFullGroup(_message.Message):
    __slots__ = ("peer",)
    PEER_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.GroupOutPeer
    def __init__(self, peer: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ...) -> None: ...

class PinMessage(_message.Message):
    __slots__ = ("sender_user_id", "group_peer", "date", "msg_rid")
    SENDER_USER_ID_FIELD_NUMBER: _ClassVar[int]
    GROUP_PEER_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    MSG_RID_FIELD_NUMBER: _ClassVar[int]
    sender_user_id: int
    group_peer: _peers_pb2.GroupOutPeer
    date: int
    msg_rid: int
    def __init__(self, sender_user_id: _Optional[int] = ..., group_peer: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ..., date: _Optional[int] = ..., msg_rid: _Optional[int] = ...) -> None: ...

class EditGroupAvatar(_message.Message):
    __slots__ = ("group_peer", "file_location", "rid", "optimizations")
    GROUP_PEER_FIELD_NUMBER: _ClassVar[int]
    FILE_LOCATION_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    OPTIMIZATIONS_FIELD_NUMBER: _ClassVar[int]
    group_peer: _peers_pb2.GroupOutPeer
    file_location: _files_pb2.FileLocation
    rid: int
    optimizations: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, group_peer: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ..., file_location: _Optional[_Union[_files_pb2.FileLocation, _Mapping]] = ..., rid: _Optional[int] = ..., optimizations: _Optional[_Iterable[int]] = ...) -> None: ...

class LoadGroupAvatars(_message.Message):
    __slots__ = ("peer",)
    PEER_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.GroupOutPeer
    def __init__(self, peer: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ...) -> None: ...

class RemoveGroupAvatar(_message.Message):
    __slots__ = ("group_peer", "rid", "optimizations", "avatar_id")
    GROUP_PEER_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    OPTIMIZATIONS_FIELD_NUMBER: _ClassVar[int]
    AVATAR_ID_FIELD_NUMBER: _ClassVar[int]
    group_peer: _peers_pb2.GroupOutPeer
    rid: int
    optimizations: _containers.RepeatedScalarFieldContainer[int]
    avatar_id: _collections_pb2.Int64Value
    def __init__(self, group_peer: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ..., rid: _Optional[int] = ..., optimizations: _Optional[_Iterable[int]] = ..., avatar_id: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ...) -> None: ...

class EditGroupTitle(_message.Message):
    __slots__ = ("group_peer", "title", "rid", "optimizations")
    GROUP_PEER_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    OPTIMIZATIONS_FIELD_NUMBER: _ClassVar[int]
    group_peer: _peers_pb2.GroupOutPeer
    title: str
    rid: int
    optimizations: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, group_peer: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ..., title: _Optional[str] = ..., rid: _Optional[int] = ..., optimizations: _Optional[_Iterable[int]] = ...) -> None: ...

class EditGroupAbout(_message.Message):
    __slots__ = ("group_peer", "rid", "about", "optimizations")
    GROUP_PEER_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    ABOUT_FIELD_NUMBER: _ClassVar[int]
    OPTIMIZATIONS_FIELD_NUMBER: _ClassVar[int]
    group_peer: _peers_pb2.GroupOutPeer
    rid: int
    about: str
    optimizations: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, group_peer: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ..., rid: _Optional[int] = ..., about: _Optional[str] = ..., optimizations: _Optional[_Iterable[int]] = ...) -> None: ...

class RevokeInviteUrl(_message.Message):
    __slots__ = ("group_peer",)
    GROUP_PEER_FIELD_NUMBER: _ClassVar[int]
    group_peer: _peers_pb2.GroupOutPeer
    def __init__(self, group_peer: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ...) -> None: ...

class UnBanUser(_message.Message):
    __slots__ = ("group_peer", "user", "optimizations")
    GROUP_PEER_FIELD_NUMBER: _ClassVar[int]
    USER_FIELD_NUMBER: _ClassVar[int]
    OPTIMIZATIONS_FIELD_NUMBER: _ClassVar[int]
    group_peer: _peers_pb2.GroupOutPeer
    user: _peers_pb2.UserOutPeer
    optimizations: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, group_peer: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ..., user: _Optional[_Union[_peers_pb2.UserOutPeer, _Mapping]] = ..., optimizations: _Optional[_Iterable[int]] = ...) -> None: ...

class KickUser(_message.Message):
    __slots__ = ("group_peer", "user", "rid", "optimizations")
    GROUP_PEER_FIELD_NUMBER: _ClassVar[int]
    USER_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    OPTIMIZATIONS_FIELD_NUMBER: _ClassVar[int]
    group_peer: _peers_pb2.GroupOutPeer
    user: _peers_pb2.UserOutPeer
    rid: int
    optimizations: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, group_peer: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ..., user: _Optional[_Union[_peers_pb2.UserOutPeer, _Mapping]] = ..., rid: _Optional[int] = ..., optimizations: _Optional[_Iterable[int]] = ...) -> None: ...

class GetGroupInviteURL(_message.Message):
    __slots__ = ("group_peer",)
    GROUP_PEER_FIELD_NUMBER: _ClassVar[int]
    group_peer: _peers_pb2.GroupOutPeer
    def __init__(self, group_peer: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ...) -> None: ...

class InviteUsers(_message.Message):
    __slots__ = ("group_peer", "rid", "users")
    GROUP_PEER_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    USERS_FIELD_NUMBER: _ClassVar[int]
    group_peer: _peers_pb2.GroupOutPeer
    rid: int
    users: _containers.RepeatedCompositeFieldContainer[_peers_pb2.UserOutPeer]
    def __init__(self, group_peer: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ..., rid: _Optional[int] = ..., users: _Optional[_Iterable[_Union[_peers_pb2.UserOutPeer, _Mapping]]] = ...) -> None: ...

class SetMemberPermissions(_message.Message):
    __slots__ = ("group", "user", "permissions")
    GROUP_FIELD_NUMBER: _ClassVar[int]
    USER_FIELD_NUMBER: _ClassVar[int]
    PERMISSIONS_FIELD_NUMBER: _ClassVar[int]
    group: _peers_pb2.GroupOutPeer
    user: _peers_pb2.UserOutPeer
    permissions: _groups_pb2.Permissions
    def __init__(self, group: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ..., user: _Optional[_Union[_peers_pb2.UserOutPeer, _Mapping]] = ..., permissions: _Optional[_Union[_groups_pb2.Permissions, _Mapping]] = ...) -> None: ...

class LoadMembers(_message.Message):
    __slots__ = ("group", "limit", "next", "condition", "fill_presence")
    GROUP_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    NEXT_FIELD_NUMBER: _ClassVar[int]
    CONDITION_FIELD_NUMBER: _ClassVar[int]
    FILL_PRESENCE_FIELD_NUMBER: _ClassVar[int]
    group: _peers_pb2.GroupOutPeer
    limit: int
    next: bytes
    condition: _groups_pb2.LoadMembersCondition
    fill_presence: _collections_pb2.BoolValue
    def __init__(self, group: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ..., limit: _Optional[int] = ..., next: _Optional[bytes] = ..., condition: _Optional[_Union[_groups_pb2.LoadMembersCondition, _Mapping]] = ..., fill_presence: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ...) -> None: ...

class GetGroupMembersCount(_message.Message):
    __slots__ = ("group",)
    GROUP_FIELD_NUMBER: _ClassVar[int]
    group: _peers_pb2.GroupOutPeer
    def __init__(self, group: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ...) -> None: ...

class RemoveSinglePin(_message.Message):
    __slots__ = ("group_peer", "rid", "date")
    GROUP_PEER_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    group_peer: _peers_pb2.GroupOutPeer
    rid: int
    date: int
    def __init__(self, group_peer: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ..., rid: _Optional[int] = ..., date: _Optional[int] = ...) -> None: ...

class RemovePin(_message.Message):
    __slots__ = ("group_peer",)
    GROUP_PEER_FIELD_NUMBER: _ClassVar[int]
    group_peer: _peers_pb2.GroupOutPeer
    def __init__(self, group_peer: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ...) -> None: ...

class RemoveUserAdmin(_message.Message):
    __slots__ = ("group_peer", "user_peer")
    GROUP_PEER_FIELD_NUMBER: _ClassVar[int]
    USER_PEER_FIELD_NUMBER: _ClassVar[int]
    group_peer: _peers_pb2.GroupOutPeer
    user_peer: _peers_pb2.UserOutPeer
    def __init__(self, group_peer: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ..., user_peer: _Optional[_Union[_peers_pb2.UserOutPeer, _Mapping]] = ...) -> None: ...

class GetGroupPreview(_message.Message):
    __slots__ = ("token",)
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    token: str
    def __init__(self, token: _Optional[str] = ...) -> None: ...

class TransferOwnership(_message.Message):
    __slots__ = ("group_peer", "new_owner")
    GROUP_PEER_FIELD_NUMBER: _ClassVar[int]
    NEW_OWNER_FIELD_NUMBER: _ClassVar[int]
    group_peer: _peers_pb2.GroupOutPeer
    new_owner: int
    def __init__(self, group_peer: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ..., new_owner: _Optional[int] = ...) -> None: ...

class SetMemberCustomTitle(_message.Message):
    __slots__ = ("group_id", "member_id", "title")
    GROUP_ID_FIELD_NUMBER: _ClassVar[int]
    MEMBER_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    group_id: int
    member_id: int
    title: str
    def __init__(self, group_id: _Optional[int] = ..., member_id: _Optional[int] = ..., title: _Optional[str] = ...) -> None: ...

class CreateGroup(_message.Message):
    __slots__ = ("rid", "title", "users", "group_type", "optimizations", "nick", "restriction")
    RID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    USERS_FIELD_NUMBER: _ClassVar[int]
    GROUP_TYPE_FIELD_NUMBER: _ClassVar[int]
    OPTIMIZATIONS_FIELD_NUMBER: _ClassVar[int]
    NICK_FIELD_NUMBER: _ClassVar[int]
    RESTRICTION_FIELD_NUMBER: _ClassVar[int]
    rid: int
    title: str
    users: _containers.RepeatedCompositeFieldContainer[_peers_pb2.UserOutPeer]
    group_type: _enums_pb2.GroupType
    optimizations: _containers.RepeatedScalarFieldContainer[_enums_pb2.UpdateOptimization]
    nick: _collections_pb2.StringValue
    restriction: _enums_pb2.Restriction
    def __init__(self, rid: _Optional[int] = ..., title: _Optional[str] = ..., users: _Optional[_Iterable[_Union[_peers_pb2.UserOutPeer, _Mapping]]] = ..., group_type: _Optional[_Union[_enums_pb2.GroupType, str]] = ..., optimizations: _Optional[_Iterable[_Union[_enums_pb2.UpdateOptimization, str]]] = ..., nick: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., restriction: _Optional[_Union[_enums_pb2.Restriction, str]] = ...) -> None: ...

class CreateGroupWelcomeMessage(_message.Message):
    __slots__ = ("group_id", "rid", "message")
    GROUP_ID_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    group_id: int
    rid: int
    message: _messaging_pb2.Message
    def __init__(self, group_id: _Optional[int] = ..., rid: _Optional[int] = ..., message: _Optional[_Union[_messaging_pb2.Message, _Mapping]] = ...) -> None: ...

class EditGroupWelcomeMessage(_message.Message):
    __slots__ = ("group_id", "rid", "message")
    GROUP_ID_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    group_id: int
    rid: int
    message: _messaging_pb2.Message
    def __init__(self, group_id: _Optional[int] = ..., rid: _Optional[int] = ..., message: _Optional[_Union[_messaging_pb2.Message, _Mapping]] = ...) -> None: ...

class GetGroupWelcomeMessages(_message.Message):
    __slots__ = ("group_id",)
    GROUP_ID_FIELD_NUMBER: _ClassVar[int]
    group_id: int
    def __init__(self, group_id: _Optional[int] = ...) -> None: ...

class DeleteGroupWelcomeMessage(_message.Message):
    __slots__ = ("group_id", "rid")
    GROUP_ID_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    group_id: int
    rid: int
    def __init__(self, group_id: _Optional[int] = ..., rid: _Optional[int] = ...) -> None: ...

class GetMyGroups(_message.Message):
    __slots__ = ("mode", "is_owner", "filters")
    MODE_FIELD_NUMBER: _ClassVar[int]
    IS_OWNER_FIELD_NUMBER: _ClassVar[int]
    FILTERS_FIELD_NUMBER: _ClassVar[int]
    mode: _enums_pb2.GetGroupMode
    is_owner: bool
    filters: _containers.RepeatedCompositeFieldContainer[_groups_pb2.GetMyGroupsFilter]
    def __init__(self, mode: _Optional[_Union[_enums_pb2.GetGroupMode, str]] = ..., is_owner: bool = ..., filters: _Optional[_Iterable[_Union[_groups_pb2.GetMyGroupsFilter, _Mapping]]] = ...) -> None: ...

class GetMutualGroups(_message.Message):
    __slots__ = ("peer",)
    PEER_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.UserOutPeer
    def __init__(self, peer: _Optional[_Union[_peers_pb2.UserOutPeer, _Mapping]] = ...) -> None: ...

class GetGroupRecommendations(_message.Message):
    __slots__ = ("source",)
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    source: _enums_pb2.Source
    def __init__(self, source: _Optional[_Union[_enums_pb2.Source, str]] = ...) -> None: ...

class GetBannedUsers(_message.Message):
    __slots__ = ("group",)
    GROUP_FIELD_NUMBER: _ClassVar[int]
    group: _peers_pb2.GroupOutPeer
    def __init__(self, group: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ...) -> None: ...

class SetSlowMode(_message.Message):
    __slots__ = ("group", "seconds")
    GROUP_FIELD_NUMBER: _ClassVar[int]
    SECONDS_FIELD_NUMBER: _ClassVar[int]
    group: _peers_pb2.GroupOutPeer
    seconds: _collections_pb2.Int32Value
    def __init__(self, group: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ..., seconds: _Optional[_Union[_collections_pb2.Int32Value, _Mapping]] = ...) -> None: ...

class SetAvailableReactions(_message.Message):
    __slots__ = ("group", "codes")
    GROUP_FIELD_NUMBER: _ClassVar[int]
    CODES_FIELD_NUMBER: _ClassVar[int]
    group: _peers_pb2.GroupOutPeer
    codes: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, group: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ..., codes: _Optional[_Iterable[str]] = ...) -> None: ...

class SetCanSeeHistory(_message.Message):
    __slots__ = ("group_peer", "can_see_history")
    GROUP_PEER_FIELD_NUMBER: _ClassVar[int]
    CAN_SEE_HISTORY_FIELD_NUMBER: _ClassVar[int]
    group_peer: _peers_pb2.GroupOutPeer
    can_see_history: bool
    def __init__(self, group_peer: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ..., can_see_history: bool = ...) -> None: ...

class SetRestriction(_message.Message):
    __slots__ = ("group_out_peer", "restriction", "nick")
    GROUP_OUT_PEER_FIELD_NUMBER: _ClassVar[int]
    RESTRICTION_FIELD_NUMBER: _ClassVar[int]
    NICK_FIELD_NUMBER: _ClassVar[int]
    group_out_peer: _peers_pb2.GroupOutPeer
    restriction: _enums_pb2.Restriction
    nick: _collections_pb2.StringValue
    def __init__(self, group_out_peer: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ..., restriction: _Optional[_Union[_enums_pb2.Restriction, str]] = ..., nick: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ...) -> None: ...

class AddDiscussionGroupAdmin(_message.Message):
    __slots__ = ("channel", "discussion_group")
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    DISCUSSION_GROUP_FIELD_NUMBER: _ClassVar[int]
    channel: _peers_pb2.GroupOutPeer
    discussion_group: _peers_pb2.GroupOutPeer
    def __init__(self, channel: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ..., discussion_group: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ...) -> None: ...

class LoadGroups(_message.Message):
    __slots__ = ("peers",)
    PEERS_FIELD_NUMBER: _ClassVar[int]
    peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.GroupOutPeer]
    def __init__(self, peers: _Optional[_Iterable[_Union[_peers_pb2.GroupOutPeer, _Mapping]]] = ...) -> None: ...

class RemoveDiscussionGroup(_message.Message):
    __slots__ = ("rid", "channel")
    RID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    rid: int
    channel: _peers_pb2.GroupOutPeer
    def __init__(self, rid: _Optional[int] = ..., channel: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ...) -> None: ...

class SetTopics(_message.Message):
    __slots__ = ("group_id", "topics_enabled", "topics_view")
    GROUP_ID_FIELD_NUMBER: _ClassVar[int]
    TOPICS_ENABLED_FIELD_NUMBER: _ClassVar[int]
    TOPICS_VIEW_FIELD_NUMBER: _ClassVar[int]
    group_id: int
    topics_enabled: bool
    topics_view: _enums_pb2.TopicsView
    def __init__(self, group_id: _Optional[int] = ..., topics_enabled: bool = ..., topics_view: _Optional[_Union[_enums_pb2.TopicsView, str]] = ...) -> None: ...

class GetMemberPermissions(_message.Message):
    __slots__ = ("group", "user")
    GROUP_FIELD_NUMBER: _ClassVar[int]
    USER_FIELD_NUMBER: _ClassVar[int]
    group: _peers_pb2.GroupOutPeer
    user: _peers_pb2.UserOutPeer
    def __init__(self, group: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ..., user: _Optional[_Union[_peers_pb2.UserOutPeer, _Mapping]] = ...) -> None: ...

class FetchGroupAdmins(_message.Message):
    __slots__ = ("group_out_peer",)
    GROUP_OUT_PEER_FIELD_NUMBER: _ClassVar[int]
    group_out_peer: _peers_pb2.GroupOutPeer
    def __init__(self, group_out_peer: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ...) -> None: ...

class EditChannelNick(_message.Message):
    __slots__ = ("group_peer", "nick", "random_id")
    GROUP_PEER_FIELD_NUMBER: _ClassVar[int]
    NICK_FIELD_NUMBER: _ClassVar[int]
    RANDOM_ID_FIELD_NUMBER: _ClassVar[int]
    group_peer: _peers_pb2.GroupOutPeer
    nick: str
    random_id: int
    def __init__(self, group_peer: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ..., nick: _Optional[str] = ..., random_id: _Optional[int] = ...) -> None: ...

class SetGroupDefaultPermissions(_message.Message):
    __slots__ = ("group", "permissions")
    GROUP_FIELD_NUMBER: _ClassVar[int]
    PERMISSIONS_FIELD_NUMBER: _ClassVar[int]
    group: _peers_pb2.GroupOutPeer
    permissions: _groups_pb2.Permissions
    def __init__(self, group: _Optional[_Union[_peers_pb2.GroupOutPeer, _Mapping]] = ..., permissions: _Optional[_Union[_groups_pb2.Permissions, _Mapping]] = ...) -> None: ...

class SetMessageCategories(_message.Message):
    __slots__ = ("channel_id", "is_enabled", "category_info")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    IS_ENABLED_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_INFO_FIELD_NUMBER: _ClassVar[int]
    channel_id: int
    is_enabled: bool
    category_info: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.CategoryInfo]
    def __init__(self, channel_id: _Optional[int] = ..., is_enabled: bool = ..., category_info: _Optional[_Iterable[_Union[_messaging_pb2.CategoryInfo, _Mapping]]] = ...) -> None: ...
