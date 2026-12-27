from ..structs import collections_pb2 as _collections_pb2
from ..structs import files_pb2 as _files_pb2
from ..structs import messaging_pb2 as _messaging_pb2
from ..structs import peers_pb2 as _peers_pb2
from ..structs import users_pb2 as _users_pb2
from .. import enums_pb2 as _enums_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Group(_message.Message):
    __slots__ = ("id", "access_hash", "title", "avatar", "is_member", "is_hidden", "ext", "group_type", "can_send_message", "nick", "became_orphaned", "state_version", "members_count", "permissions", "default_permissions", "owner_uid", "available_reactions", "is_suspend", "ex_info", "linked_group_peer_id", "discussion_group_enabled", "restriction", "sign_messages", "slow_mode_enabled", "topics_enabled")
    ID_FIELD_NUMBER: _ClassVar[int]
    ACCESS_HASH_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    AVATAR_FIELD_NUMBER: _ClassVar[int]
    IS_MEMBER_FIELD_NUMBER: _ClassVar[int]
    IS_HIDDEN_FIELD_NUMBER: _ClassVar[int]
    EXT_FIELD_NUMBER: _ClassVar[int]
    GROUP_TYPE_FIELD_NUMBER: _ClassVar[int]
    CAN_SEND_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    NICK_FIELD_NUMBER: _ClassVar[int]
    BECAME_ORPHANED_FIELD_NUMBER: _ClassVar[int]
    STATE_VERSION_FIELD_NUMBER: _ClassVar[int]
    MEMBERS_COUNT_FIELD_NUMBER: _ClassVar[int]
    PERMISSIONS_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_PERMISSIONS_FIELD_NUMBER: _ClassVar[int]
    OWNER_UID_FIELD_NUMBER: _ClassVar[int]
    AVAILABLE_REACTIONS_FIELD_NUMBER: _ClassVar[int]
    IS_SUSPEND_FIELD_NUMBER: _ClassVar[int]
    EX_INFO_FIELD_NUMBER: _ClassVar[int]
    LINKED_GROUP_PEER_ID_FIELD_NUMBER: _ClassVar[int]
    DISCUSSION_GROUP_ENABLED_FIELD_NUMBER: _ClassVar[int]
    RESTRICTION_FIELD_NUMBER: _ClassVar[int]
    SIGN_MESSAGES_FIELD_NUMBER: _ClassVar[int]
    SLOW_MODE_ENABLED_FIELD_NUMBER: _ClassVar[int]
    TOPICS_ENABLED_FIELD_NUMBER: _ClassVar[int]
    id: int
    access_hash: int
    title: str
    avatar: _files_pb2.Avatar
    is_member: _collections_pb2.BoolValue
    is_hidden: _collections_pb2.BoolValue
    ext: _collections_pb2.MapValue
    group_type: _enums_pb2.GroupType
    can_send_message: _collections_pb2.BoolValue
    nick: _collections_pb2.StringValue
    became_orphaned: _collections_pb2.BoolValue
    state_version: _collections_pb2.Int64Value
    members_count: _collections_pb2.Int32Value
    permissions: Permissions
    default_permissions: Permissions
    owner_uid: _collections_pb2.Int32Value
    available_reactions: _containers.RepeatedScalarFieldContainer[str]
    is_suspend: _collections_pb2.BoolValue
    ex_info: _peers_pb2.ExInfo
    linked_group_peer_id: _collections_pb2.Int32Value
    discussion_group_enabled: _collections_pb2.BoolValue
    restriction: _enums_pb2.Restriction
    sign_messages: _collections_pb2.BoolValue
    slow_mode_enabled: _collections_pb2.BoolValue
    topics_enabled: _collections_pb2.BoolValue
    def __init__(self, id: _Optional[int] = ..., access_hash: _Optional[int] = ..., title: _Optional[str] = ..., avatar: _Optional[_Union[_files_pb2.Avatar, _Mapping]] = ..., is_member: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., is_hidden: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., ext: _Optional[_Union[_collections_pb2.MapValue, _Mapping]] = ..., group_type: _Optional[_Union[_enums_pb2.GroupType, str]] = ..., can_send_message: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., nick: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., became_orphaned: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., state_version: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ..., members_count: _Optional[_Union[_collections_pb2.Int32Value, _Mapping]] = ..., permissions: _Optional[_Union[Permissions, _Mapping]] = ..., default_permissions: _Optional[_Union[Permissions, _Mapping]] = ..., owner_uid: _Optional[_Union[_collections_pb2.Int32Value, _Mapping]] = ..., available_reactions: _Optional[_Iterable[str]] = ..., is_suspend: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., ex_info: _Optional[_Union[_peers_pb2.ExInfo, _Mapping]] = ..., linked_group_peer_id: _Optional[_Union[_collections_pb2.Int32Value, _Mapping]] = ..., discussion_group_enabled: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., restriction: _Optional[_Union[_enums_pb2.Restriction, str]] = ..., sign_messages: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., slow_mode_enabled: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., topics_enabled: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ...) -> None: ...

class FullGroup(_message.Message):
    __slots__ = ("id", "access_hash", "title", "avatar", "owner_uid", "create_date", "group_type", "is_member", "ext", "members_count", "nick", "became_orphaned", "permissions", "default_permissions", "theme", "about", "members", "ex_info", "pin", "restriction", "advertisement_type", "channel_native_ad_tag_id", "channel_banner_ad_tag_id", "available_reactions", "is_suspend", "linked_group_peer_id", "discussion_group_enabled", "privacy_bar_mode", "sign_messages", "slow_mode_seconds", "slow_mode_next_send_date", "message_categorization_enabled", "message_categories", "topics_enabled", "pins", "total_pins", "pins_page_size")
    ID_FIELD_NUMBER: _ClassVar[int]
    ACCESS_HASH_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    AVATAR_FIELD_NUMBER: _ClassVar[int]
    OWNER_UID_FIELD_NUMBER: _ClassVar[int]
    CREATE_DATE_FIELD_NUMBER: _ClassVar[int]
    GROUP_TYPE_FIELD_NUMBER: _ClassVar[int]
    IS_MEMBER_FIELD_NUMBER: _ClassVar[int]
    EXT_FIELD_NUMBER: _ClassVar[int]
    MEMBERS_COUNT_FIELD_NUMBER: _ClassVar[int]
    NICK_FIELD_NUMBER: _ClassVar[int]
    BECAME_ORPHANED_FIELD_NUMBER: _ClassVar[int]
    PERMISSIONS_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_PERMISSIONS_FIELD_NUMBER: _ClassVar[int]
    THEME_FIELD_NUMBER: _ClassVar[int]
    ABOUT_FIELD_NUMBER: _ClassVar[int]
    MEMBERS_FIELD_NUMBER: _ClassVar[int]
    EX_INFO_FIELD_NUMBER: _ClassVar[int]
    PIN_FIELD_NUMBER: _ClassVar[int]
    RESTRICTION_FIELD_NUMBER: _ClassVar[int]
    ADVERTISEMENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_NATIVE_AD_TAG_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_BANNER_AD_TAG_ID_FIELD_NUMBER: _ClassVar[int]
    AVAILABLE_REACTIONS_FIELD_NUMBER: _ClassVar[int]
    IS_SUSPEND_FIELD_NUMBER: _ClassVar[int]
    LINKED_GROUP_PEER_ID_FIELD_NUMBER: _ClassVar[int]
    DISCUSSION_GROUP_ENABLED_FIELD_NUMBER: _ClassVar[int]
    PRIVACY_BAR_MODE_FIELD_NUMBER: _ClassVar[int]
    SIGN_MESSAGES_FIELD_NUMBER: _ClassVar[int]
    SLOW_MODE_SECONDS_FIELD_NUMBER: _ClassVar[int]
    SLOW_MODE_NEXT_SEND_DATE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_CATEGORIZATION_ENABLED_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_CATEGORIES_FIELD_NUMBER: _ClassVar[int]
    TOPICS_ENABLED_FIELD_NUMBER: _ClassVar[int]
    PINS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_PINS_FIELD_NUMBER: _ClassVar[int]
    PINS_PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    id: int
    access_hash: int
    title: str
    avatar: _files_pb2.Avatar
    owner_uid: int
    create_date: int
    group_type: _enums_pb2.GroupType
    is_member: _collections_pb2.BoolValue
    ext: _collections_pb2.MapValue
    members_count: _collections_pb2.Int32Value
    nick: _collections_pb2.StringValue
    became_orphaned: _collections_pb2.BoolValue
    permissions: Permissions
    default_permissions: Permissions
    theme: _collections_pb2.StringValue
    about: _collections_pb2.StringValue
    members: _containers.RepeatedCompositeFieldContainer[Member]
    ex_info: _peers_pb2.ExInfo
    pin: _messaging_pb2.MessageContainer
    restriction: _enums_pb2.Restriction
    advertisement_type: _enums_pb2.AdvertisementType
    channel_native_ad_tag_id: _collections_pb2.StringValue
    channel_banner_ad_tag_id: _collections_pb2.StringValue
    available_reactions: _containers.RepeatedScalarFieldContainer[str]
    is_suspend: _collections_pb2.BoolValue
    linked_group_peer_id: _collections_pb2.Int32Value
    discussion_group_enabled: _collections_pb2.BoolValue
    privacy_bar_mode: _enums_pb2.PrivacyBarMode
    sign_messages: _collections_pb2.BoolValue
    slow_mode_seconds: _collections_pb2.Int32Value
    slow_mode_next_send_date: _collections_pb2.Int64Value
    message_categorization_enabled: _collections_pb2.BoolValue
    message_categories: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.MessageCategory]
    topics_enabled: _collections_pb2.BoolValue
    pins: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.MessageContainer]
    total_pins: int
    pins_page_size: int
    def __init__(self, id: _Optional[int] = ..., access_hash: _Optional[int] = ..., title: _Optional[str] = ..., avatar: _Optional[_Union[_files_pb2.Avatar, _Mapping]] = ..., owner_uid: _Optional[int] = ..., create_date: _Optional[int] = ..., group_type: _Optional[_Union[_enums_pb2.GroupType, str]] = ..., is_member: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., ext: _Optional[_Union[_collections_pb2.MapValue, _Mapping]] = ..., members_count: _Optional[_Union[_collections_pb2.Int32Value, _Mapping]] = ..., nick: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., became_orphaned: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., permissions: _Optional[_Union[Permissions, _Mapping]] = ..., default_permissions: _Optional[_Union[Permissions, _Mapping]] = ..., theme: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., about: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., members: _Optional[_Iterable[_Union[Member, _Mapping]]] = ..., ex_info: _Optional[_Union[_peers_pb2.ExInfo, _Mapping]] = ..., pin: _Optional[_Union[_messaging_pb2.MessageContainer, _Mapping]] = ..., restriction: _Optional[_Union[_enums_pb2.Restriction, str]] = ..., advertisement_type: _Optional[_Union[_enums_pb2.AdvertisementType, str]] = ..., channel_native_ad_tag_id: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., channel_banner_ad_tag_id: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., available_reactions: _Optional[_Iterable[str]] = ..., is_suspend: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., linked_group_peer_id: _Optional[_Union[_collections_pb2.Int32Value, _Mapping]] = ..., discussion_group_enabled: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., privacy_bar_mode: _Optional[_Union[_enums_pb2.PrivacyBarMode, str]] = ..., sign_messages: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., slow_mode_seconds: _Optional[_Union[_collections_pb2.Int32Value, _Mapping]] = ..., slow_mode_next_send_date: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ..., message_categorization_enabled: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., message_categories: _Optional[_Iterable[_Union[_messaging_pb2.MessageCategory, _Mapping]]] = ..., topics_enabled: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., pins: _Optional[_Iterable[_Union[_messaging_pb2.MessageContainer, _Mapping]]] = ..., total_pins: _Optional[int] = ..., pins_page_size: _Optional[int] = ...) -> None: ...

class PublicGroup(_message.Message):
    __slots__ = ("id", "access_hash", "title", "members_count", "friends_count", "description", "avatar")
    ID_FIELD_NUMBER: _ClassVar[int]
    ACCESS_HASH_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    MEMBERS_COUNT_FIELD_NUMBER: _ClassVar[int]
    FRIENDS_COUNT_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    AVATAR_FIELD_NUMBER: _ClassVar[int]
    id: int
    access_hash: int
    title: str
    members_count: int
    friends_count: int
    description: str
    avatar: _files_pb2.Avatar
    def __init__(self, id: _Optional[int] = ..., access_hash: _Optional[int] = ..., title: _Optional[str] = ..., members_count: _Optional[int] = ..., friends_count: _Optional[int] = ..., description: _Optional[str] = ..., avatar: _Optional[_Union[_files_pb2.Avatar, _Mapping]] = ...) -> None: ...

class Permissions(_message.Message):
    __slots__ = ("see_message", "delete_message", "kick_user", "pin_message", "invite_user", "add_admin", "change_info", "send_message", "see_members", "edit_message", "send_media", "send_gif_stickers", "reply_to_story", "forward_message_from", "send_gift_packet", "start_call", "send_link_message", "send_forwarded_message", "add_story", "manage_call", "create_topic")
    SEE_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    DELETE_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    KICK_USER_FIELD_NUMBER: _ClassVar[int]
    PIN_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    INVITE_USER_FIELD_NUMBER: _ClassVar[int]
    ADD_ADMIN_FIELD_NUMBER: _ClassVar[int]
    CHANGE_INFO_FIELD_NUMBER: _ClassVar[int]
    SEND_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    SEE_MEMBERS_FIELD_NUMBER: _ClassVar[int]
    EDIT_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    SEND_MEDIA_FIELD_NUMBER: _ClassVar[int]
    SEND_GIF_STICKERS_FIELD_NUMBER: _ClassVar[int]
    REPLY_TO_STORY_FIELD_NUMBER: _ClassVar[int]
    FORWARD_MESSAGE_FROM_FIELD_NUMBER: _ClassVar[int]
    SEND_GIFT_PACKET_FIELD_NUMBER: _ClassVar[int]
    START_CALL_FIELD_NUMBER: _ClassVar[int]
    SEND_LINK_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    SEND_FORWARDED_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    ADD_STORY_FIELD_NUMBER: _ClassVar[int]
    MANAGE_CALL_FIELD_NUMBER: _ClassVar[int]
    CREATE_TOPIC_FIELD_NUMBER: _ClassVar[int]
    see_message: bool
    delete_message: bool
    kick_user: bool
    pin_message: bool
    invite_user: bool
    add_admin: bool
    change_info: bool
    send_message: bool
    see_members: bool
    edit_message: bool
    send_media: _collections_pb2.BoolValue
    send_gif_stickers: _collections_pb2.BoolValue
    reply_to_story: _collections_pb2.BoolValue
    forward_message_from: _collections_pb2.BoolValue
    send_gift_packet: _collections_pb2.BoolValue
    start_call: _collections_pb2.BoolValue
    send_link_message: _collections_pb2.BoolValue
    send_forwarded_message: _collections_pb2.BoolValue
    add_story: _collections_pb2.BoolValue
    manage_call: _collections_pb2.BoolValue
    create_topic: _collections_pb2.BoolValue
    def __init__(self, see_message: bool = ..., delete_message: bool = ..., kick_user: bool = ..., pin_message: bool = ..., invite_user: bool = ..., add_admin: bool = ..., change_info: bool = ..., send_message: bool = ..., see_members: bool = ..., edit_message: bool = ..., send_media: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., send_gif_stickers: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., reply_to_story: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., forward_message_from: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., send_gift_packet: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., start_call: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., send_link_message: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., send_forwarded_message: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., add_story: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., manage_call: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., create_topic: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ...) -> None: ...

class LoadMembersCondition(_message.Message):
    __slots__ = ("excepted_permissions", "contacts", "query")
    EXCEPTED_PERMISSIONS_FIELD_NUMBER: _ClassVar[int]
    CONTACTS_FIELD_NUMBER: _ClassVar[int]
    QUERY_FIELD_NUMBER: _ClassVar[int]
    excepted_permissions: _collections_pb2.BoolValue
    contacts: _collections_pb2.BoolValue
    query: _collections_pb2.StringValue
    def __init__(self, excepted_permissions: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., contacts: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., query: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ...) -> None: ...

class Member(_message.Message):
    __slots__ = ("uid", "inviter_uid", "date", "is_admin", "promoter_user_id", "promoted_at", "permissions", "title", "user_presence")
    UID_FIELD_NUMBER: _ClassVar[int]
    INVITER_UID_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    IS_ADMIN_FIELD_NUMBER: _ClassVar[int]
    PROMOTER_USER_ID_FIELD_NUMBER: _ClassVar[int]
    PROMOTED_AT_FIELD_NUMBER: _ClassVar[int]
    PERMISSIONS_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    USER_PRESENCE_FIELD_NUMBER: _ClassVar[int]
    uid: int
    inviter_uid: int
    date: int
    is_admin: _collections_pb2.BoolValue
    promoter_user_id: _collections_pb2.Int32Value
    promoted_at: _collections_pb2.Int64Value
    permissions: Permissions
    title: _collections_pb2.StringValue
    user_presence: _users_pb2.UserPresence
    def __init__(self, uid: _Optional[int] = ..., inviter_uid: _Optional[int] = ..., date: _Optional[int] = ..., is_admin: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., promoter_user_id: _Optional[_Union[_collections_pb2.Int32Value, _Mapping]] = ..., promoted_at: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ..., permissions: _Optional[_Union[Permissions, _Mapping]] = ..., title: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., user_presence: _Optional[_Union[_users_pb2.UserPresence, _Mapping]] = ...) -> None: ...

class FilterOwner(_message.Message):
    __slots__ = ("is_owner",)
    IS_OWNER_FIELD_NUMBER: _ClassVar[int]
    is_owner: bool
    def __init__(self, is_owner: bool = ...) -> None: ...

class FilterAdmin(_message.Message):
    __slots__ = ("is_admin",)
    IS_ADMIN_FIELD_NUMBER: _ClassVar[int]
    is_admin: bool
    def __init__(self, is_admin: bool = ...) -> None: ...

class FilterGroupType(_message.Message):
    __slots__ = ("group_type",)
    GROUP_TYPE_FIELD_NUMBER: _ClassVar[int]
    group_type: _enums_pb2.GroupType
    def __init__(self, group_type: _Optional[_Union[_enums_pb2.GroupType, str]] = ...) -> None: ...

class FilterRestriction(_message.Message):
    __slots__ = ("restriction",)
    RESTRICTION_FIELD_NUMBER: _ClassVar[int]
    restriction: _enums_pb2.Restriction
    def __init__(self, restriction: _Optional[_Union[_enums_pb2.Restriction, str]] = ...) -> None: ...

class FilterMembersCount(_message.Message):
    __slots__ = ("min_count",)
    MIN_COUNT_FIELD_NUMBER: _ClassVar[int]
    min_count: int
    def __init__(self, min_count: _Optional[int] = ...) -> None: ...

class GetMyGroupsFilter(_message.Message):
    __slots__ = ("filter_owner", "filter_admin", "filter_group_type", "filter_restriction", "filter_members_count")
    FILTER_OWNER_FIELD_NUMBER: _ClassVar[int]
    FILTER_ADMIN_FIELD_NUMBER: _ClassVar[int]
    FILTER_GROUP_TYPE_FIELD_NUMBER: _ClassVar[int]
    FILTER_RESTRICTION_FIELD_NUMBER: _ClassVar[int]
    FILTER_MEMBERS_COUNT_FIELD_NUMBER: _ClassVar[int]
    filter_owner: FilterOwner
    filter_admin: FilterAdmin
    filter_group_type: FilterGroupType
    filter_restriction: FilterRestriction
    filter_members_count: FilterMembersCount
    def __init__(self, filter_owner: _Optional[_Union[FilterOwner, _Mapping]] = ..., filter_admin: _Optional[_Union[FilterAdmin, _Mapping]] = ..., filter_group_type: _Optional[_Union[FilterGroupType, _Mapping]] = ..., filter_restriction: _Optional[_Union[FilterRestriction, _Mapping]] = ..., filter_members_count: _Optional[_Union[FilterMembersCount, _Mapping]] = ...) -> None: ...

class BannedUser(_message.Message):
    __slots__ = ("banned_user", "banner_user")
    BANNED_USER_FIELD_NUMBER: _ClassVar[int]
    BANNER_USER_FIELD_NUMBER: _ClassVar[int]
    banned_user: _peers_pb2.UserOutPeer
    banner_user: _peers_pb2.UserOutPeer
    def __init__(self, banned_user: _Optional[_Union[_peers_pb2.UserOutPeer, _Mapping]] = ..., banner_user: _Optional[_Union[_peers_pb2.UserOutPeer, _Mapping]] = ...) -> None: ...
