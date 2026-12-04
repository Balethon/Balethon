from ..structs import collections_pb2 as _collections_pb2
from ..structs import files_pb2 as _files_pb2
from ..structs import peers_pb2 as _peers_pb2
from .. import enums_pb2 as _enums_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class UserOnline(_message.Message):
    __slots__ = ("peer", "expires_at")
    PEER_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.UserOutPeer
    expires_at: _collections_pb2.Int64Value
    def __init__(self, peer: _Optional[_Union[_peers_pb2.UserOutPeer, _Mapping]] = ..., expires_at: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ...) -> None: ...

class UserOffline(_message.Message):
    __slots__ = ("peer", "user_last_seen_unknown", "date", "unknown_last_seen_value")
    PEER_FIELD_NUMBER: _ClassVar[int]
    USER_LAST_SEEN_UNKNOWN_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    UNKNOWN_LAST_SEEN_VALUE_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.UserOutPeer
    user_last_seen_unknown: _collections_pb2.BoolValue
    date: _collections_pb2.Int64Value
    unknown_last_seen_value: _enums_pb2.UnknownLastSeenValue
    def __init__(self, peer: _Optional[_Union[_peers_pb2.UserOutPeer, _Mapping]] = ..., user_last_seen_unknown: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., date: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ..., unknown_last_seen_value: _Optional[_Union[_enums_pb2.UnknownLastSeenValue, str]] = ...) -> None: ...

class UserPresence(_message.Message):
    __slots__ = ("user_online", "user_offline")
    USER_ONLINE_FIELD_NUMBER: _ClassVar[int]
    USER_OFFLINE_FIELD_NUMBER: _ClassVar[int]
    user_online: UserOnline
    user_offline: UserOffline
    def __init__(self, user_online: _Optional[_Union[UserOnline, _Mapping]] = ..., user_offline: _Optional[_Union[UserOffline, _Mapping]] = ...) -> None: ...

class IntroPhoto(_message.Message):
    __slots__ = ("thumb", "width", "height")
    THUMB_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    thumb: _files_pb2.FastThumb
    width: int
    height: int
    def __init__(self, thumb: _Optional[_Union[_files_pb2.FastThumb, _Mapping]] = ..., width: _Optional[int] = ..., height: _Optional[int] = ...) -> None: ...

class IntroGif(_message.Message):
    __slots__ = ("thumb", "width", "height")
    THUMB_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    thumb: _files_pb2.FastThumb
    width: int
    height: int
    def __init__(self, thumb: _Optional[_Union[_files_pb2.FastThumb, _Mapping]] = ..., width: _Optional[int] = ..., height: _Optional[int] = ...) -> None: ...

class MediaExt(_message.Message):
    __slots__ = ("intro_gif", "intro_photo")
    INTRO_GIF_FIELD_NUMBER: _ClassVar[int]
    INTRO_PHOTO_FIELD_NUMBER: _ClassVar[int]
    intro_gif: IntroGif
    intro_photo: IntroPhoto
    def __init__(self, intro_gif: _Optional[_Union[IntroGif, _Mapping]] = ..., intro_photo: _Optional[_Union[IntroPhoto, _Mapping]] = ...) -> None: ...

class IntroMedia(_message.Message):
    __slots__ = ("file_location", "file_size", "mime_type", "file_name", "media_extra")
    FILE_LOCATION_FIELD_NUMBER: _ClassVar[int]
    FILE_SIZE_FIELD_NUMBER: _ClassVar[int]
    MIME_TYPE_FIELD_NUMBER: _ClassVar[int]
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    MEDIA_EXTRA_FIELD_NUMBER: _ClassVar[int]
    file_location: _files_pb2.FileLocation
    file_size: int
    mime_type: str
    file_name: str
    media_extra: MediaExt
    def __init__(self, file_location: _Optional[_Union[_files_pb2.FileLocation, _Mapping]] = ..., file_size: _Optional[int] = ..., mime_type: _Optional[str] = ..., file_name: _Optional[str] = ..., media_extra: _Optional[_Union[MediaExt, _Mapping]] = ...) -> None: ...

class IntroMessage(_message.Message):
    __slots__ = ("text", "media")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    MEDIA_FIELD_NUMBER: _ClassVar[int]
    text: _collections_pb2.StringValue
    media: IntroMedia
    def __init__(self, text: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., media: _Optional[_Union[IntroMedia, _Mapping]] = ...) -> None: ...

class Intro(_message.Message):
    __slots__ = ("text", "file_location", "width", "height", "file_size", "mime_type", "file_name", "thumb")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    FILE_LOCATION_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    FILE_SIZE_FIELD_NUMBER: _ClassVar[int]
    MIME_TYPE_FIELD_NUMBER: _ClassVar[int]
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    THUMB_FIELD_NUMBER: _ClassVar[int]
    text: _collections_pb2.StringValue
    file_location: _files_pb2.FileLocation
    width: int
    height: int
    file_size: int
    mime_type: str
    file_name: str
    thumb: _files_pb2.FastThumb
    def __init__(self, text: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., file_location: _Optional[_Union[_files_pb2.FileLocation, _Mapping]] = ..., width: _Optional[int] = ..., height: _Optional[int] = ..., file_size: _Optional[int] = ..., mime_type: _Optional[str] = ..., file_name: _Optional[str] = ..., thumb: _Optional[_Union[_files_pb2.FastThumb, _Mapping]] = ...) -> None: ...

class StartBot(_message.Message):
    __slots__ = ("start_param",)
    START_PARAM_FIELD_NUMBER: _ClassVar[int]
    start_param: _collections_pb2.StringValue
    def __init__(self, start_param: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ...) -> None: ...

class OpenMiniapp(_message.Message):
    __slots__ = ("short_name", "startapp_param")
    SHORT_NAME_FIELD_NUMBER: _ClassVar[int]
    STARTAPP_PARAM_FIELD_NUMBER: _ClassVar[int]
    short_name: _collections_pb2.StringValue
    startapp_param: _collections_pb2.StringValue
    def __init__(self, short_name: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., startapp_param: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ...) -> None: ...

class ServiceAction(_message.Message):
    __slots__ = ("start_bot", "open_miniapp")
    START_BOT_FIELD_NUMBER: _ClassVar[int]
    OPEN_MINIAPP_FIELD_NUMBER: _ClassVar[int]
    start_bot: StartBot
    open_miniapp: OpenMiniapp
    def __init__(self, start_bot: _Optional[_Union[StartBot, _Mapping]] = ..., open_miniapp: _Optional[_Union[OpenMiniapp, _Mapping]] = ...) -> None: ...

class Service(_message.Message):
    __slots__ = ("id", "name", "icon", "is_shortcut", "action")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ICON_FIELD_NUMBER: _ClassVar[int]
    IS_SHORTCUT_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    id: int
    name: str
    icon: _files_pb2.FileLocation
    is_shortcut: bool
    action: ServiceAction
    def __init__(self, id: _Optional[int] = ..., name: _Optional[str] = ..., icon: _Optional[_Union[_files_pb2.FileLocation, _Mapping]] = ..., is_shortcut: bool = ..., action: _Optional[_Union[ServiceAction, _Mapping]] = ...) -> None: ...

class BotExInfo(_message.Message):
    __slots__ = ("bot_active_users", "has_main_mini_app", "intro", "intro_message", "has_timche_profile", "has_multiple_topics", "allow_topic_creation", "services")
    BOT_ACTIVE_USERS_FIELD_NUMBER: _ClassVar[int]
    HAS_MAIN_MINI_APP_FIELD_NUMBER: _ClassVar[int]
    INTRO_FIELD_NUMBER: _ClassVar[int]
    INTRO_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    HAS_TIMCHE_PROFILE_FIELD_NUMBER: _ClassVar[int]
    HAS_MULTIPLE_TOPICS_FIELD_NUMBER: _ClassVar[int]
    ALLOW_TOPIC_CREATION_FIELD_NUMBER: _ClassVar[int]
    SERVICES_FIELD_NUMBER: _ClassVar[int]
    bot_active_users: _collections_pb2.StringValue
    has_main_mini_app: _collections_pb2.BoolValue
    intro: Intro
    intro_message: IntroMessage
    has_timche_profile: _collections_pb2.BoolValue
    has_multiple_topics: bool
    allow_topic_creation: bool
    services: _containers.RepeatedCompositeFieldContainer[Service]
    def __init__(self, bot_active_users: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., has_main_mini_app: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., intro: _Optional[_Union[Intro, _Mapping]] = ..., intro_message: _Optional[_Union[IntroMessage, _Mapping]] = ..., has_timche_profile: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., has_multiple_topics: bool = ..., allow_topic_creation: bool = ..., services: _Optional[_Iterable[_Union[Service, _Mapping]]] = ...) -> None: ...

class ContactRecord(_message.Message):
    __slots__ = ("type", "string_value", "long_value", "title", "subtitle", "type_spec")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    STRING_VALUE_FIELD_NUMBER: _ClassVar[int]
    LONG_VALUE_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    SUBTITLE_FIELD_NUMBER: _ClassVar[int]
    TYPE_SPEC_FIELD_NUMBER: _ClassVar[int]
    type: _enums_pb2.ContactType
    string_value: _collections_pb2.StringValue
    long_value: _collections_pb2.Int64Value
    title: _collections_pb2.StringValue
    subtitle: _collections_pb2.StringValue
    type_spec: _collections_pb2.StringValue
    def __init__(self, type: _Optional[_Union[_enums_pb2.ContactType, str]] = ..., string_value: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., long_value: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ..., title: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., subtitle: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., type_spec: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ...) -> None: ...

class BotCommand(_message.Message):
    __slots__ = ("slash_command", "description", "loc_key")
    SLASH_COMMAND_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    LOC_KEY_FIELD_NUMBER: _ClassVar[int]
    slash_command: str
    description: str
    loc_key: _collections_pb2.StringValue
    def __init__(self, slash_command: _Optional[str] = ..., description: _Optional[str] = ..., loc_key: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ...) -> None: ...

class User(_message.Message):
    __slots__ = ("id", "access_hash", "name", "local_name", "sex", "avatar", "is_bot", "nick", "ext", "state_version", "is_deleted", "contact_info", "puppeteer", "created_at", "ex_info", "bot_ex_info")
    class ExtEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: _collections_pb2.RawValue
        def __init__(self, key: _Optional[str] = ..., value: _Optional[_Union[_collections_pb2.RawValue, _Mapping]] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    ACCESS_HASH_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    LOCAL_NAME_FIELD_NUMBER: _ClassVar[int]
    SEX_FIELD_NUMBER: _ClassVar[int]
    AVATAR_FIELD_NUMBER: _ClassVar[int]
    IS_BOT_FIELD_NUMBER: _ClassVar[int]
    NICK_FIELD_NUMBER: _ClassVar[int]
    EXT_FIELD_NUMBER: _ClassVar[int]
    STATE_VERSION_FIELD_NUMBER: _ClassVar[int]
    IS_DELETED_FIELD_NUMBER: _ClassVar[int]
    CONTACT_INFO_FIELD_NUMBER: _ClassVar[int]
    PUPPETEER_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    EX_INFO_FIELD_NUMBER: _ClassVar[int]
    BOT_EX_INFO_FIELD_NUMBER: _ClassVar[int]
    id: int
    access_hash: int
    name: str
    local_name: _collections_pb2.StringValue
    sex: _enums_pb2.Sex
    avatar: _files_pb2.Avatar
    is_bot: _collections_pb2.BoolValue
    nick: _collections_pb2.StringValue
    ext: _containers.MessageMap[str, _collections_pb2.RawValue]
    state_version: _collections_pb2.Int64Value
    is_deleted: _collections_pb2.BoolValue
    contact_info: _containers.RepeatedCompositeFieldContainer[ContactRecord]
    puppeteer: _enums_pb2.Puppeteer
    created_at: _collections_pb2.Int64Value
    ex_info: _peers_pb2.ExInfo
    bot_ex_info: BotExInfo
    def __init__(self, id: _Optional[int] = ..., access_hash: _Optional[int] = ..., name: _Optional[str] = ..., local_name: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., sex: _Optional[_Union[_enums_pb2.Sex, str]] = ..., avatar: _Optional[_Union[_files_pb2.Avatar, _Mapping]] = ..., is_bot: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., nick: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., ext: _Optional[_Mapping[str, _collections_pb2.RawValue]] = ..., state_version: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ..., is_deleted: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., contact_info: _Optional[_Iterable[_Union[ContactRecord, _Mapping]]] = ..., puppeteer: _Optional[_Union[_enums_pb2.Puppeteer, str]] = ..., created_at: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ..., ex_info: _Optional[_Union[_peers_pb2.ExInfo, _Mapping]] = ..., bot_ex_info: _Optional[_Union[BotExInfo, _Mapping]] = ...) -> None: ...

class FullUser(_message.Message):
    __slots__ = ("id", "access_hash", "name", "local_name", "nick", "avatar", "about", "contact_info", "is_bot", "sex", "ex_info", "bot_commands", "is_blocked", "is_deleted", "is_contact", "ext", "preferred_languages", "time_zone", "default_bank_account", "default_card_number", "puppeteer", "created_at", "privacy_bar_mode", "privacy_allowed_to_invite", "bot_ex_info")
    class ExtEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: _collections_pb2.RawValue
        def __init__(self, key: _Optional[str] = ..., value: _Optional[_Union[_collections_pb2.RawValue, _Mapping]] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    ACCESS_HASH_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    LOCAL_NAME_FIELD_NUMBER: _ClassVar[int]
    NICK_FIELD_NUMBER: _ClassVar[int]
    AVATAR_FIELD_NUMBER: _ClassVar[int]
    ABOUT_FIELD_NUMBER: _ClassVar[int]
    CONTACT_INFO_FIELD_NUMBER: _ClassVar[int]
    IS_BOT_FIELD_NUMBER: _ClassVar[int]
    SEX_FIELD_NUMBER: _ClassVar[int]
    EX_INFO_FIELD_NUMBER: _ClassVar[int]
    BOT_COMMANDS_FIELD_NUMBER: _ClassVar[int]
    IS_BLOCKED_FIELD_NUMBER: _ClassVar[int]
    IS_DELETED_FIELD_NUMBER: _ClassVar[int]
    IS_CONTACT_FIELD_NUMBER: _ClassVar[int]
    EXT_FIELD_NUMBER: _ClassVar[int]
    PREFERRED_LANGUAGES_FIELD_NUMBER: _ClassVar[int]
    TIME_ZONE_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_BANK_ACCOUNT_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_CARD_NUMBER_FIELD_NUMBER: _ClassVar[int]
    PUPPETEER_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    PRIVACY_BAR_MODE_FIELD_NUMBER: _ClassVar[int]
    PRIVACY_ALLOWED_TO_INVITE_FIELD_NUMBER: _ClassVar[int]
    BOT_EX_INFO_FIELD_NUMBER: _ClassVar[int]
    id: int
    access_hash: int
    name: str
    local_name: _collections_pb2.StringValue
    nick: _collections_pb2.StringValue
    avatar: _files_pb2.Avatar
    about: _collections_pb2.StringValue
    contact_info: _containers.RepeatedCompositeFieldContainer[ContactRecord]
    is_bot: _collections_pb2.BoolValue
    sex: _enums_pb2.Sex
    ex_info: _peers_pb2.ExInfo
    bot_commands: _containers.RepeatedCompositeFieldContainer[BotCommand]
    is_blocked: _collections_pb2.BoolValue
    is_deleted: _collections_pb2.BoolValue
    is_contact: _collections_pb2.BoolValue
    ext: _containers.MessageMap[str, _collections_pb2.RawValue]
    preferred_languages: _containers.RepeatedScalarFieldContainer[str]
    time_zone: _collections_pb2.StringValue
    default_bank_account: _collections_pb2.StringValue
    default_card_number: _collections_pb2.StringValue
    puppeteer: _enums_pb2.Puppeteer
    created_at: _collections_pb2.Int64Value
    privacy_bar_mode: _enums_pb2.PrivacyBarMode
    privacy_allowed_to_invite: _collections_pb2.BoolValue
    bot_ex_info: BotExInfo
    def __init__(self, id: _Optional[int] = ..., access_hash: _Optional[int] = ..., name: _Optional[str] = ..., local_name: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., nick: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., avatar: _Optional[_Union[_files_pb2.Avatar, _Mapping]] = ..., about: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., contact_info: _Optional[_Iterable[_Union[ContactRecord, _Mapping]]] = ..., is_bot: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., sex: _Optional[_Union[_enums_pb2.Sex, str]] = ..., ex_info: _Optional[_Union[_peers_pb2.ExInfo, _Mapping]] = ..., bot_commands: _Optional[_Iterable[_Union[BotCommand, _Mapping]]] = ..., is_blocked: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., is_deleted: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., is_contact: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., ext: _Optional[_Mapping[str, _collections_pb2.RawValue]] = ..., preferred_languages: _Optional[_Iterable[str]] = ..., time_zone: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., default_bank_account: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., default_card_number: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., puppeteer: _Optional[_Union[_enums_pb2.Puppeteer, str]] = ..., created_at: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ..., privacy_bar_mode: _Optional[_Union[_enums_pb2.PrivacyBarMode, str]] = ..., privacy_allowed_to_invite: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., bot_ex_info: _Optional[_Union[BotExInfo, _Mapping]] = ...) -> None: ...

class FullUserLegacy(_message.Message):
    __slots__ = ("id", "contact_info", "about", "preferred_languages", "time_zone", "bot_commands", "ext", "is_blocked", "ex_info", "default_bank_account", "default_card_number", "is_deleted", "is_contact", "puppeteer", "created_at", "privacy_bar_mode", "privacy_allowed_to_invite")
    class ExtEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: _collections_pb2.RawValue
        def __init__(self, key: _Optional[str] = ..., value: _Optional[_Union[_collections_pb2.RawValue, _Mapping]] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    CONTACT_INFO_FIELD_NUMBER: _ClassVar[int]
    ABOUT_FIELD_NUMBER: _ClassVar[int]
    PREFERRED_LANGUAGES_FIELD_NUMBER: _ClassVar[int]
    TIME_ZONE_FIELD_NUMBER: _ClassVar[int]
    BOT_COMMANDS_FIELD_NUMBER: _ClassVar[int]
    EXT_FIELD_NUMBER: _ClassVar[int]
    IS_BLOCKED_FIELD_NUMBER: _ClassVar[int]
    EX_INFO_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_BANK_ACCOUNT_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_CARD_NUMBER_FIELD_NUMBER: _ClassVar[int]
    IS_DELETED_FIELD_NUMBER: _ClassVar[int]
    IS_CONTACT_FIELD_NUMBER: _ClassVar[int]
    PUPPETEER_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    PRIVACY_BAR_MODE_FIELD_NUMBER: _ClassVar[int]
    PRIVACY_ALLOWED_TO_INVITE_FIELD_NUMBER: _ClassVar[int]
    id: int
    contact_info: _containers.RepeatedCompositeFieldContainer[ContactRecord]
    about: _collections_pb2.StringValue
    preferred_languages: _containers.RepeatedScalarFieldContainer[str]
    time_zone: _collections_pb2.StringValue
    bot_commands: _containers.RepeatedCompositeFieldContainer[BotCommand]
    ext: _containers.MessageMap[str, _collections_pb2.RawValue]
    is_blocked: _collections_pb2.BoolValue
    ex_info: _peers_pb2.ExInfo
    default_bank_account: _collections_pb2.StringValue
    default_card_number: _collections_pb2.StringValue
    is_deleted: _collections_pb2.BoolValue
    is_contact: _collections_pb2.BoolValue
    puppeteer: _enums_pb2.Puppeteer
    created_at: _collections_pb2.Int64Value
    privacy_bar_mode: _enums_pb2.PrivacyBarMode
    privacy_allowed_to_invite: _collections_pb2.BoolValue
    def __init__(self, id: _Optional[int] = ..., contact_info: _Optional[_Iterable[_Union[ContactRecord, _Mapping]]] = ..., about: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., preferred_languages: _Optional[_Iterable[str]] = ..., time_zone: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., bot_commands: _Optional[_Iterable[_Union[BotCommand, _Mapping]]] = ..., ext: _Optional[_Mapping[str, _collections_pb2.RawValue]] = ..., is_blocked: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., ex_info: _Optional[_Union[_peers_pb2.ExInfo, _Mapping]] = ..., default_bank_account: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., default_card_number: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., is_deleted: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., is_contact: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., puppeteer: _Optional[_Union[_enums_pb2.Puppeteer, str]] = ..., created_at: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ..., privacy_bar_mode: _Optional[_Union[_enums_pb2.PrivacyBarMode, str]] = ..., privacy_allowed_to_invite: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ...) -> None: ...

class PhoneToImport(_message.Message):
    __slots__ = ("phone_number", "name")
    PHONE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    phone_number: int
    name: _collections_pb2.StringValue
    def __init__(self, phone_number: _Optional[int] = ..., name: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ...) -> None: ...

class Privacy(_message.Message):
    __slots__ = ("invite_privacy", "presence_privacy", "money_transfer_privacy")
    INVITE_PRIVACY_FIELD_NUMBER: _ClassVar[int]
    PRESENCE_PRIVACY_FIELD_NUMBER: _ClassVar[int]
    MONEY_TRANSFER_PRIVACY_FIELD_NUMBER: _ClassVar[int]
    invite_privacy: _enums_pb2.PrivacyStatus
    presence_privacy: _enums_pb2.PrivacyStatus
    money_transfer_privacy: _enums_pb2.PrivacyStatus
    def __init__(self, invite_privacy: _Optional[_Union[_enums_pb2.PrivacyStatus, str]] = ..., presence_privacy: _Optional[_Union[_enums_pb2.PrivacyStatus, str]] = ..., money_transfer_privacy: _Optional[_Union[_enums_pb2.PrivacyStatus, str]] = ...) -> None: ...

class UserCardNo(_message.Message):
    __slots__ = ("user_id", "default_card_no")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_CARD_NO_FIELD_NUMBER: _ClassVar[int]
    user_id: int
    default_card_no: str
    def __init__(self, user_id: _Optional[int] = ..., default_card_no: _Optional[str] = ...) -> None: ...
