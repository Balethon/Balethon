from ..structs import collections_pb2 as _collections_pb2
from ..structs import files_pb2 as _files_pb2
from ..structs import peers_pb2 as _peers_pb2
from ..structs import poll_pb2 as _poll_pb2
from ..structs import enrichment_pb2 as _enrichment_pb2
from .. import enums_pb2 as _enums_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class DocumentExPhoto(_message.Message):
    __slots__ = ("w", "h")
    W_FIELD_NUMBER: _ClassVar[int]
    H_FIELD_NUMBER: _ClassVar[int]
    w: int
    h: int
    def __init__(self, w: _Optional[int] = ..., h: _Optional[int] = ...) -> None: ...

class DocumentExVideo(_message.Message):
    __slots__ = ("w", "h", "duration")
    W_FIELD_NUMBER: _ClassVar[int]
    H_FIELD_NUMBER: _ClassVar[int]
    DURATION_FIELD_NUMBER: _ClassVar[int]
    w: int
    h: int
    duration: int
    def __init__(self, w: _Optional[int] = ..., h: _Optional[int] = ..., duration: _Optional[int] = ...) -> None: ...

class DocumentExVoice(_message.Message):
    __slots__ = ("duration", "transcript")
    DURATION_FIELD_NUMBER: _ClassVar[int]
    TRANSCRIPT_FIELD_NUMBER: _ClassVar[int]
    duration: int
    transcript: _collections_pb2.StringValue
    def __init__(self, duration: _Optional[int] = ..., transcript: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ...) -> None: ...

class DocumentExGif(_message.Message):
    __slots__ = ("w", "h", "duration")
    W_FIELD_NUMBER: _ClassVar[int]
    H_FIELD_NUMBER: _ClassVar[int]
    DURATION_FIELD_NUMBER: _ClassVar[int]
    w: int
    h: int
    duration: int
    def __init__(self, w: _Optional[int] = ..., h: _Optional[int] = ..., duration: _Optional[int] = ...) -> None: ...

class DocumentExAudio(_message.Message):
    __slots__ = ("duration", "album", "artist", "genre", "track", "cover")
    DURATION_FIELD_NUMBER: _ClassVar[int]
    ALBUM_FIELD_NUMBER: _ClassVar[int]
    ARTIST_FIELD_NUMBER: _ClassVar[int]
    GENRE_FIELD_NUMBER: _ClassVar[int]
    TRACK_FIELD_NUMBER: _ClassVar[int]
    COVER_FIELD_NUMBER: _ClassVar[int]
    duration: int
    album: str
    artist: str
    genre: str
    track: str
    cover: _collections_pb2.BytesValue
    def __init__(self, duration: _Optional[int] = ..., album: _Optional[str] = ..., artist: _Optional[str] = ..., genre: _Optional[str] = ..., track: _Optional[str] = ..., cover: _Optional[_Union[_collections_pb2.BytesValue, _Mapping]] = ...) -> None: ...

class DocumentEx(_message.Message):
    __slots__ = ("document_ex_photo", "document_ex_video", "document_ex_voice", "document_ex_gif", "document_ex_audio")
    DOCUMENT_EX_PHOTO_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_EX_VIDEO_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_EX_VOICE_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_EX_GIF_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_EX_AUDIO_FIELD_NUMBER: _ClassVar[int]
    document_ex_photo: DocumentExPhoto
    document_ex_video: DocumentExVideo
    document_ex_voice: DocumentExVoice
    document_ex_gif: DocumentExGif
    document_ex_audio: DocumentExAudio
    def __init__(self, document_ex_photo: _Optional[_Union[DocumentExPhoto, _Mapping]] = ..., document_ex_video: _Optional[_Union[DocumentExVideo, _Mapping]] = ..., document_ex_voice: _Optional[_Union[DocumentExVoice, _Mapping]] = ..., document_ex_gif: _Optional[_Union[DocumentExGif, _Mapping]] = ..., document_ex_audio: _Optional[_Union[DocumentExAudio, _Mapping]] = ...) -> None: ...

class MessageTag(_message.Message):
    __slots__ = ("text",)
    TEXT_FIELD_NUMBER: _ClassVar[int]
    text: str
    def __init__(self, text: _Optional[str] = ...) -> None: ...

class TextCommand(_message.Message):
    __slots__ = ("command", "args")
    COMMAND_FIELD_NUMBER: _ClassVar[int]
    ARGS_FIELD_NUMBER: _ClassVar[int]
    command: str
    args: str
    def __init__(self, command: _Optional[str] = ..., args: _Optional[str] = ...) -> None: ...

class TextExMarkdown(_message.Message):
    __slots__ = ("markdown",)
    MARKDOWN_FIELD_NUMBER: _ClassVar[int]
    markdown: str
    def __init__(self, markdown: _Optional[str] = ...) -> None: ...

class ParagraphStyle(_message.Message):
    __slots__ = ("show_paragraph", "paragraph_color", "bg_color")
    SHOW_PARAGRAPH_FIELD_NUMBER: _ClassVar[int]
    PARAGRAPH_COLOR_FIELD_NUMBER: _ClassVar[int]
    BG_COLOR_FIELD_NUMBER: _ClassVar[int]
    show_paragraph: _collections_pb2.BoolValue
    paragraph_color: _files_pb2.Color
    bg_color: _files_pb2.Color
    def __init__(self, show_paragraph: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., paragraph_color: _Optional[_Union[_files_pb2.Color, _Mapping]] = ..., bg_color: _Optional[_Union[_files_pb2.Color, _Mapping]] = ...) -> None: ...

class TextModernField(_message.Message):
    __slots__ = ("title", "value", "is_short")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    IS_SHORT_FIELD_NUMBER: _ClassVar[int]
    title: str
    value: str
    is_short: _collections_pb2.BoolValue
    def __init__(self, title: _Optional[str] = ..., value: _Optional[str] = ..., is_short: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ...) -> None: ...

class TextModernAttach(_message.Message):
    __slots__ = ("title", "title_url", "title_icon", "text", "style", "fields")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    TITLE_URL_FIELD_NUMBER: _ClassVar[int]
    TITLE_ICON_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    STYLE_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    title: _collections_pb2.StringValue
    title_url: _collections_pb2.StringValue
    title_icon: _files_pb2.ImageLocation
    text: _collections_pb2.StringValue
    style: ParagraphStyle
    fields: _containers.RepeatedCompositeFieldContainer[TextModernField]
    def __init__(self, title: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., title_url: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., title_icon: _Optional[_Union[_files_pb2.ImageLocation, _Mapping]] = ..., text: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., style: _Optional[_Union[ParagraphStyle, _Mapping]] = ..., fields: _Optional[_Iterable[_Union[TextModernField, _Mapping]]] = ...) -> None: ...

class TextModernMessage(_message.Message):
    __slots__ = ("text", "sender_name_override", "sender_photo_override", "style", "attaches")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    SENDER_NAME_OVERRIDE_FIELD_NUMBER: _ClassVar[int]
    SENDER_PHOTO_OVERRIDE_FIELD_NUMBER: _ClassVar[int]
    STYLE_FIELD_NUMBER: _ClassVar[int]
    ATTACHES_FIELD_NUMBER: _ClassVar[int]
    text: _collections_pb2.StringValue
    sender_name_override: _collections_pb2.StringValue
    sender_photo_override: _files_pb2.Avatar
    style: ParagraphStyle
    attaches: _containers.RepeatedCompositeFieldContainer[TextModernAttach]
    def __init__(self, text: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., sender_name_override: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., sender_photo_override: _Optional[_Union[_files_pb2.Avatar, _Mapping]] = ..., style: _Optional[_Union[ParagraphStyle, _Mapping]] = ..., attaches: _Optional[_Iterable[_Union[TextModernAttach, _Mapping]]] = ...) -> None: ...

class TextLinkPreview(_message.Message):
    __slots__ = ("link_preview",)
    LINK_PREVIEW_FIELD_NUMBER: _ClassVar[int]
    link_preview: _enrichment_pb2.LinkPreview
    def __init__(self, link_preview: _Optional[_Union[_enrichment_pb2.LinkPreview, _Mapping]] = ...) -> None: ...

class TextMessageEx(_message.Message):
    __slots__ = ("text_command", "text_ex_markdown", "text_modern_message", "text_link_preview")
    TEXT_COMMAND_FIELD_NUMBER: _ClassVar[int]
    TEXT_EX_MARKDOWN_FIELD_NUMBER: _ClassVar[int]
    TEXT_MODERN_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    TEXT_LINK_PREVIEW_FIELD_NUMBER: _ClassVar[int]
    text_command: TextCommand
    text_ex_markdown: TextExMarkdown
    text_modern_message: TextModernMessage
    text_link_preview: TextLinkPreview
    def __init__(self, text_command: _Optional[_Union[TextCommand, _Mapping]] = ..., text_ex_markdown: _Optional[_Union[TextExMarkdown, _Mapping]] = ..., text_modern_message: _Optional[_Union[TextModernMessage, _Mapping]] = ..., text_link_preview: _Optional[_Union[TextLinkPreview, _Mapping]] = ...) -> None: ...

class DocumentMessage(_message.Message):
    __slots__ = ("file_id", "access_hash", "file_size", "name", "mime_type", "thumb", "ext", "caption", "check_sum", "algorithm", "file_storage_version", "grouped_id", "message_tag", "expires_at")
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    ACCESS_HASH_FIELD_NUMBER: _ClassVar[int]
    FILE_SIZE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    MIME_TYPE_FIELD_NUMBER: _ClassVar[int]
    THUMB_FIELD_NUMBER: _ClassVar[int]
    EXT_FIELD_NUMBER: _ClassVar[int]
    CAPTION_FIELD_NUMBER: _ClassVar[int]
    CHECK_SUM_FIELD_NUMBER: _ClassVar[int]
    ALGORITHM_FIELD_NUMBER: _ClassVar[int]
    FILE_STORAGE_VERSION_FIELD_NUMBER: _ClassVar[int]
    GROUPED_ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TAG_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    file_id: int
    access_hash: int
    file_size: int
    name: str
    mime_type: str
    thumb: _files_pb2.FastThumb
    ext: DocumentEx
    caption: TextMessage
    check_sum: _collections_pb2.StringValue
    algorithm: _collections_pb2.StringValue
    file_storage_version: _collections_pb2.Int32Value
    grouped_id: _collections_pb2.Int64Value
    message_tag: MessageTag
    expires_at: int
    def __init__(self, file_id: _Optional[int] = ..., access_hash: _Optional[int] = ..., file_size: _Optional[int] = ..., name: _Optional[str] = ..., mime_type: _Optional[str] = ..., thumb: _Optional[_Union[_files_pb2.FastThumb, _Mapping]] = ..., ext: _Optional[_Union[DocumentEx, _Mapping]] = ..., caption: _Optional[_Union[TextMessage, _Mapping]] = ..., check_sum: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., algorithm: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., file_storage_version: _Optional[_Union[_collections_pb2.Int32Value, _Mapping]] = ..., grouped_id: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ..., message_tag: _Optional[_Union[MessageTag, _Mapping]] = ..., expires_at: _Optional[int] = ...) -> None: ...

class TextMessage(_message.Message):
    __slots__ = ("text", "mentions", "ext", "message_tag")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    MENTIONS_FIELD_NUMBER: _ClassVar[int]
    EXT_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TAG_FIELD_NUMBER: _ClassVar[int]
    text: str
    mentions: _containers.RepeatedScalarFieldContainer[int]
    ext: TextMessageEx
    message_tag: MessageTag
    def __init__(self, text: _Optional[str] = ..., mentions: _Optional[_Iterable[int]] = ..., ext: _Optional[_Union[TextMessageEx, _Mapping]] = ..., message_tag: _Optional[_Union[MessageTag, _Mapping]] = ...) -> None: ...

class InlineKeyboardMarkup(_message.Message):
    __slots__ = ("list_of_button_lists",)
    LIST_OF_BUTTON_LISTS_FIELD_NUMBER: _ClassVar[int]
    list_of_button_lists: _containers.RepeatedCompositeFieldContainer[InlineKeyboardButtonList]
    def __init__(self, list_of_button_lists: _Optional[_Iterable[_Union[InlineKeyboardButtonList, _Mapping]]] = ...) -> None: ...

class InlineKeyboardButtonList(_message.Message):
    __slots__ = ("button_list",)
    BUTTON_LIST_FIELD_NUMBER: _ClassVar[int]
    button_list: _containers.RepeatedCompositeFieldContainer[InlineKeyboardButton]
    def __init__(self, button_list: _Optional[_Iterable[_Union[InlineKeyboardButton, _Mapping]]] = ...) -> None: ...

class InlineKeyboardButton(_message.Message):
    __slots__ = ("text", "url", "callback_data")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    CALLBACK_DATA_FIELD_NUMBER: _ClassVar[int]
    text: str
    url: _collections_pb2.StringValue
    callback_data: _collections_pb2.StringValue
    def __init__(self, text: _Optional[str] = ..., url: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., callback_data: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ...) -> None: ...

class ReplyKeyboardMarkup(_message.Message):
    __slots__ = ("list_of_button_lists",)
    LIST_OF_BUTTON_LISTS_FIELD_NUMBER: _ClassVar[int]
    list_of_button_lists: _containers.RepeatedCompositeFieldContainer[ListOfKeyboardButton]
    def __init__(self, list_of_button_lists: _Optional[_Iterable[_Union[ListOfKeyboardButton, _Mapping]]] = ...) -> None: ...

class ListOfKeyboardButton(_message.Message):
    __slots__ = ("button_list",)
    BUTTON_LIST_FIELD_NUMBER: _ClassVar[int]
    button_list: _containers.RepeatedCompositeFieldContainer[KeyboardButton]
    def __init__(self, button_list: _Optional[_Iterable[_Union[KeyboardButton, _Mapping]]] = ...) -> None: ...

class KeyboardButton(_message.Message):
    __slots__ = ("text", "request_contact", "request_location")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    REQUEST_CONTACT_FIELD_NUMBER: _ClassVar[int]
    REQUEST_LOCATION_FIELD_NUMBER: _ClassVar[int]
    text: str
    request_contact: _collections_pb2.BoolValue
    request_location: _collections_pb2.BoolValue
    def __init__(self, text: _Optional[str] = ..., request_contact: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., request_location: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ...) -> None: ...

class ReplyKeyboardRemove(_message.Message):
    __slots__ = ("remove_keyboard", "selective")
    REMOVE_KEYBOARD_FIELD_NUMBER: _ClassVar[int]
    SELECTIVE_FIELD_NUMBER: _ClassVar[int]
    remove_keyboard: bool
    selective: _collections_pb2.BoolValue
    def __init__(self, remove_keyboard: bool = ..., selective: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ...) -> None: ...

class TemplateMessage(_message.Message):
    __slots__ = ("general_message", "template_message_id", "response_type", "inline_keyboard_markup", "reply_keyboard_markup", "reply_keyboard_remove")
    GENERAL_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    TEMPLATE_MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    RESPONSE_TYPE_FIELD_NUMBER: _ClassVar[int]
    INLINE_KEYBOARD_MARKUP_FIELD_NUMBER: _ClassVar[int]
    REPLY_KEYBOARD_MARKUP_FIELD_NUMBER: _ClassVar[int]
    REPLY_KEYBOARD_REMOVE_FIELD_NUMBER: _ClassVar[int]
    general_message: Message
    template_message_id: int
    response_type: _collections_pb2.StringValue
    inline_keyboard_markup: InlineKeyboardMarkup
    reply_keyboard_markup: ReplyKeyboardMarkup
    reply_keyboard_remove: ReplyKeyboardRemove
    def __init__(self, general_message: _Optional[_Union[Message, _Mapping]] = ..., template_message_id: _Optional[int] = ..., response_type: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., inline_keyboard_markup: _Optional[_Union[InlineKeyboardMarkup, _Mapping]] = ..., reply_keyboard_markup: _Optional[_Union[ReplyKeyboardMarkup, _Mapping]] = ..., reply_keyboard_remove: _Optional[_Union[ReplyKeyboardRemove, _Mapping]] = ...) -> None: ...

class JsonMessage(_message.Message):
    __slots__ = ("raw_json",)
    RAW_JSON_FIELD_NUMBER: _ClassVar[int]
    raw_json: str
    def __init__(self, raw_json: _Optional[str] = ...) -> None: ...

class ServiceExBecameOrphaned(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ServiceExChangedAbout(_message.Message):
    __slots__ = ("about",)
    ABOUT_FIELD_NUMBER: _ClassVar[int]
    about: _collections_pb2.StringValue
    def __init__(self, about: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ...) -> None: ...

class ServiceExChangedAvatar(_message.Message):
    __slots__ = ("avatar",)
    AVATAR_FIELD_NUMBER: _ClassVar[int]
    avatar: _files_pb2.Avatar
    def __init__(self, avatar: _Optional[_Union[_files_pb2.Avatar, _Mapping]] = ...) -> None: ...

class ServiceExChangedNick(_message.Message):
    __slots__ = ("nick",)
    NICK_FIELD_NUMBER: _ClassVar[int]
    nick: _collections_pb2.StringValue
    def __init__(self, nick: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ...) -> None: ...

class ServiceExChangedTitle(_message.Message):
    __slots__ = ("title",)
    TITLE_FIELD_NUMBER: _ClassVar[int]
    title: str
    def __init__(self, title: _Optional[str] = ...) -> None: ...

class ServiceExChangedTopic(_message.Message):
    __slots__ = ("topic",)
    TOPIC_FIELD_NUMBER: _ClassVar[int]
    topic: _collections_pb2.StringValue
    def __init__(self, topic: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ...) -> None: ...

class ServiceExChatArchived(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ServiceExChatRestored(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ServiceExContactRegistered(_message.Message):
    __slots__ = ("uid",)
    UID_FIELD_NUMBER: _ClassVar[int]
    uid: int
    def __init__(self, uid: _Optional[int] = ...) -> None: ...

class ServiceExGroupCreated(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ServiceExPhoneCall(_message.Message):
    __slots__ = ("duration", "start_date", "discard_reason", "is_video")
    DURATION_FIELD_NUMBER: _ClassVar[int]
    START_DATE_FIELD_NUMBER: _ClassVar[int]
    DISCARD_REASON_FIELD_NUMBER: _ClassVar[int]
    IS_VIDEO_FIELD_NUMBER: _ClassVar[int]
    duration: int
    start_date: _collections_pb2.Int64Value
    discard_reason: _enums_pb2.CallDiscardReason
    is_video: _collections_pb2.BoolValue
    def __init__(self, duration: _Optional[int] = ..., start_date: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ..., discard_reason: _Optional[_Union[_enums_pb2.CallDiscardReason, str]] = ..., is_video: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ...) -> None: ...

class ServiceExPhoneMissed(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ServiceExUserInvited(_message.Message):
    __slots__ = ("invited_uid",)
    INVITED_UID_FIELD_NUMBER: _ClassVar[int]
    invited_uid: int
    def __init__(self, invited_uid: _Optional[int] = ...) -> None: ...

class ServiceExUserJoined(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ServiceExUserKicked(_message.Message):
    __slots__ = ("kicked_uid",)
    KICKED_UID_FIELD_NUMBER: _ClassVar[int]
    kicked_uid: int
    def __init__(self, kicked_uid: _Optional[int] = ...) -> None: ...

class ServiceExUserLeft(_message.Message):
    __slots__ = ("left_uid",)
    LEFT_UID_FIELD_NUMBER: _ClassVar[int]
    left_uid: int
    def __init__(self, left_uid: _Optional[int] = ...) -> None: ...

class ServiceExGiftPacketOpened(_message.Message):
    __slots__ = ("user_id", "msg_rid", "msg_date")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    MSG_RID_FIELD_NUMBER: _ClassVar[int]
    MSG_DATE_FIELD_NUMBER: _ClassVar[int]
    user_id: int
    msg_rid: int
    msg_date: int
    def __init__(self, user_id: _Optional[int] = ..., msg_rid: _Optional[int] = ..., msg_date: _Optional[int] = ...) -> None: ...

class ServiceExGiftPacketOpenedCompact(_message.Message):
    __slots__ = ("last_user_id", "others_count", "msg_rid", "msg_date")
    LAST_USER_ID_FIELD_NUMBER: _ClassVar[int]
    OTHERS_COUNT_FIELD_NUMBER: _ClassVar[int]
    MSG_RID_FIELD_NUMBER: _ClassVar[int]
    MSG_DATE_FIELD_NUMBER: _ClassVar[int]
    last_user_id: int
    others_count: int
    msg_rid: int
    msg_date: int
    def __init__(self, last_user_id: _Optional[int] = ..., others_count: _Optional[int] = ..., msg_rid: _Optional[int] = ..., msg_date: _Optional[int] = ...) -> None: ...

class ServiceExNewUserWelcome(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ServiceExMiniAppDataSent(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ServiceExAnonymousContact(_message.Message):
    __slots__ = ("desc",)
    DESC_FIELD_NUMBER: _ClassVar[int]
    desc: _collections_pb2.StringValue
    def __init__(self, desc: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ...) -> None: ...

class ServiceExPassportDataSent(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ServiceExTopicCreated(_message.Message):
    __slots__ = ("title", "emoji")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    EMOJI_FIELD_NUMBER: _ClassVar[int]
    title: _collections_pb2.StringValue
    emoji: _collections_pb2.StringValue
    def __init__(self, title: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ..., emoji: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ...) -> None: ...

class ServiceExTopicOpened(_message.Message):
    __slots__ = ("topic_id", "opener_id")
    TOPIC_ID_FIELD_NUMBER: _ClassVar[int]
    OPENER_ID_FIELD_NUMBER: _ClassVar[int]
    topic_id: MessageId
    opener_id: int
    def __init__(self, topic_id: _Optional[_Union[MessageId, _Mapping]] = ..., opener_id: _Optional[int] = ...) -> None: ...

class ServiceExTopicClosed(_message.Message):
    __slots__ = ("topic_id", "closer_id")
    TOPIC_ID_FIELD_NUMBER: _ClassVar[int]
    CLOSER_ID_FIELD_NUMBER: _ClassVar[int]
    topic_id: MessageId
    closer_id: int
    def __init__(self, topic_id: _Optional[_Union[MessageId, _Mapping]] = ..., closer_id: _Optional[int] = ...) -> None: ...

class ServiceExTopicRenamed(_message.Message):
    __slots__ = ("topic_id", "title", "emoji", "renamer_id", "previous_title", "previous_emoji")
    TOPIC_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    EMOJI_FIELD_NUMBER: _ClassVar[int]
    RENAMER_ID_FIELD_NUMBER: _ClassVar[int]
    PREVIOUS_TITLE_FIELD_NUMBER: _ClassVar[int]
    PREVIOUS_EMOJI_FIELD_NUMBER: _ClassVar[int]
    topic_id: MessageId
    title: str
    emoji: str
    renamer_id: int
    previous_title: str
    previous_emoji: str
    def __init__(self, topic_id: _Optional[_Union[MessageId, _Mapping]] = ..., title: _Optional[str] = ..., emoji: _Optional[str] = ..., renamer_id: _Optional[int] = ..., previous_title: _Optional[str] = ..., previous_emoji: _Optional[str] = ...) -> None: ...

class ServiceEx(_message.Message):
    __slots__ = ("service_ex_became_orphaned", "service_ex_changed_about", "service_ex_changed_avatar", "service_ex_changed_nick", "service_ex_changed_title", "service_ex_changed_topic", "service_ex_chat_archived", "service_ex_chat_restored", "service_ex_contact_registered", "service_ex_group_created", "service_ex_phone_call", "service_ex_phone_missed", "service_ex_user_invited", "service_ex_user_joined", "service_ex_user_kicked", "service_ex_user_left", "service_ex_gift_packet_opened", "service_ex_gift_packet_opened_compact", "service_ex_new_user_welcome", "service_ex_mini_app_data_sent", "service_ex_anonymous_contact", "service_ex_passport_data_sent", "service_ex_topic_created", "service_ex_topic_opened", "service_ex_topic_closed", "service_ex_topic_renamed")
    SERVICE_EX_BECAME_ORPHANED_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_CHANGED_ABOUT_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_CHANGED_AVATAR_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_CHANGED_NICK_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_CHANGED_TITLE_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_CHANGED_TOPIC_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_CHAT_ARCHIVED_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_CHAT_RESTORED_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_CONTACT_REGISTERED_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_GROUP_CREATED_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_PHONE_CALL_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_PHONE_MISSED_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_USER_INVITED_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_USER_JOINED_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_USER_KICKED_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_USER_LEFT_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_GIFT_PACKET_OPENED_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_GIFT_PACKET_OPENED_COMPACT_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_NEW_USER_WELCOME_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_MINI_APP_DATA_SENT_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_ANONYMOUS_CONTACT_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_PASSPORT_DATA_SENT_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_TOPIC_CREATED_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_TOPIC_OPENED_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_TOPIC_CLOSED_FIELD_NUMBER: _ClassVar[int]
    SERVICE_EX_TOPIC_RENAMED_FIELD_NUMBER: _ClassVar[int]
    service_ex_became_orphaned: ServiceExBecameOrphaned
    service_ex_changed_about: ServiceExChangedAbout
    service_ex_changed_avatar: ServiceExChangedAvatar
    service_ex_changed_nick: ServiceExChangedNick
    service_ex_changed_title: ServiceExChangedTitle
    service_ex_changed_topic: ServiceExChangedTopic
    service_ex_chat_archived: ServiceExChatArchived
    service_ex_chat_restored: ServiceExChatRestored
    service_ex_contact_registered: ServiceExContactRegistered
    service_ex_group_created: ServiceExGroupCreated
    service_ex_phone_call: ServiceExPhoneCall
    service_ex_phone_missed: ServiceExPhoneMissed
    service_ex_user_invited: ServiceExUserInvited
    service_ex_user_joined: ServiceExUserJoined
    service_ex_user_kicked: ServiceExUserKicked
    service_ex_user_left: ServiceExUserLeft
    service_ex_gift_packet_opened: ServiceExGiftPacketOpened
    service_ex_gift_packet_opened_compact: ServiceExGiftPacketOpenedCompact
    service_ex_new_user_welcome: ServiceExNewUserWelcome
    service_ex_mini_app_data_sent: ServiceExMiniAppDataSent
    service_ex_anonymous_contact: ServiceExAnonymousContact
    service_ex_passport_data_sent: ServiceExPassportDataSent
    service_ex_topic_created: ServiceExTopicCreated
    service_ex_topic_opened: ServiceExTopicOpened
    service_ex_topic_closed: ServiceExTopicClosed
    service_ex_topic_renamed: ServiceExTopicRenamed
    def __init__(self, service_ex_became_orphaned: _Optional[_Union[ServiceExBecameOrphaned, _Mapping]] = ..., service_ex_changed_about: _Optional[_Union[ServiceExChangedAbout, _Mapping]] = ..., service_ex_changed_avatar: _Optional[_Union[ServiceExChangedAvatar, _Mapping]] = ..., service_ex_changed_nick: _Optional[_Union[ServiceExChangedNick, _Mapping]] = ..., service_ex_changed_title: _Optional[_Union[ServiceExChangedTitle, _Mapping]] = ..., service_ex_changed_topic: _Optional[_Union[ServiceExChangedTopic, _Mapping]] = ..., service_ex_chat_archived: _Optional[_Union[ServiceExChatArchived, _Mapping]] = ..., service_ex_chat_restored: _Optional[_Union[ServiceExChatRestored, _Mapping]] = ..., service_ex_contact_registered: _Optional[_Union[ServiceExContactRegistered, _Mapping]] = ..., service_ex_group_created: _Optional[_Union[ServiceExGroupCreated, _Mapping]] = ..., service_ex_phone_call: _Optional[_Union[ServiceExPhoneCall, _Mapping]] = ..., service_ex_phone_missed: _Optional[_Union[ServiceExPhoneMissed, _Mapping]] = ..., service_ex_user_invited: _Optional[_Union[ServiceExUserInvited, _Mapping]] = ..., service_ex_user_joined: _Optional[_Union[ServiceExUserJoined, _Mapping]] = ..., service_ex_user_kicked: _Optional[_Union[ServiceExUserKicked, _Mapping]] = ..., service_ex_user_left: _Optional[_Union[ServiceExUserLeft, _Mapping]] = ..., service_ex_gift_packet_opened: _Optional[_Union[ServiceExGiftPacketOpened, _Mapping]] = ..., service_ex_gift_packet_opened_compact: _Optional[_Union[ServiceExGiftPacketOpenedCompact, _Mapping]] = ..., service_ex_new_user_welcome: _Optional[_Union[ServiceExNewUserWelcome, _Mapping]] = ..., service_ex_mini_app_data_sent: _Optional[_Union[ServiceExMiniAppDataSent, _Mapping]] = ..., service_ex_anonymous_contact: _Optional[_Union[ServiceExAnonymousContact, _Mapping]] = ..., service_ex_passport_data_sent: _Optional[_Union[ServiceExPassportDataSent, _Mapping]] = ..., service_ex_topic_created: _Optional[_Union[ServiceExTopicCreated, _Mapping]] = ..., service_ex_topic_opened: _Optional[_Union[ServiceExTopicOpened, _Mapping]] = ..., service_ex_topic_closed: _Optional[_Union[ServiceExTopicClosed, _Mapping]] = ..., service_ex_topic_renamed: _Optional[_Union[ServiceExTopicRenamed, _Mapping]] = ...) -> None: ...

class ServiceMessage(_message.Message):
    __slots__ = ("text", "ext")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    EXT_FIELD_NUMBER: _ClassVar[int]
    text: str
    ext: ServiceEx
    def __init__(self, text: _Optional[str] = ..., ext: _Optional[_Union[ServiceEx, _Mapping]] = ...) -> None: ...

class StickerMessage(_message.Message):
    __slots__ = ("sticker_id", "fast_preview", "image512", "image256", "sticker_collection_id", "sticker_collection_access_hash", "format", "animation")
    STICKER_ID_FIELD_NUMBER: _ClassVar[int]
    FAST_PREVIEW_FIELD_NUMBER: _ClassVar[int]
    IMAGE512_FIELD_NUMBER: _ClassVar[int]
    IMAGE256_FIELD_NUMBER: _ClassVar[int]
    STICKER_COLLECTION_ID_FIELD_NUMBER: _ClassVar[int]
    STICKER_COLLECTION_ACCESS_HASH_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    ANIMATION_FIELD_NUMBER: _ClassVar[int]
    sticker_id: _collections_pb2.Int32Value
    fast_preview: _collections_pb2.BytesValue
    image512: _files_pb2.ImageLocation
    image256: _files_pb2.ImageLocation
    sticker_collection_id: _collections_pb2.Int32Value
    sticker_collection_access_hash: _collections_pb2.Int64Value
    format: _enums_pb2.StickerFormat
    animation: _files_pb2.ImageLocation
    def __init__(self, sticker_id: _Optional[_Union[_collections_pb2.Int32Value, _Mapping]] = ..., fast_preview: _Optional[_Union[_collections_pb2.BytesValue, _Mapping]] = ..., image512: _Optional[_Union[_files_pb2.ImageLocation, _Mapping]] = ..., image256: _Optional[_Union[_files_pb2.ImageLocation, _Mapping]] = ..., sticker_collection_id: _Optional[_Union[_collections_pb2.Int32Value, _Mapping]] = ..., sticker_collection_access_hash: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ..., format: _Optional[_Union[_enums_pb2.StickerFormat, str]] = ..., animation: _Optional[_Union[_files_pb2.ImageLocation, _Mapping]] = ...) -> None: ...

class PollMessage(_message.Message):
    __slots__ = ("question", "options", "is_anonymous", "type", "result", "poll_id")
    QUESTION_FIELD_NUMBER: _ClassVar[int]
    OPTIONS_FIELD_NUMBER: _ClassVar[int]
    IS_ANONYMOUS_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    RESULT_FIELD_NUMBER: _ClassVar[int]
    POLL_ID_FIELD_NUMBER: _ClassVar[int]
    question: str
    options: _containers.RepeatedCompositeFieldContainer[_poll_pb2.PollOption]
    is_anonymous: bool
    type: _enums_pb2.PollType
    result: _poll_pb2.PollResult
    poll_id: int
    def __init__(self, question: _Optional[str] = ..., options: _Optional[_Iterable[_Union[_poll_pb2.PollOption, _Mapping]]] = ..., is_anonymous: bool = ..., type: _Optional[_Union[_enums_pb2.PollType, str]] = ..., result: _Optional[_Union[_poll_pb2.PollResult, _Mapping]] = ..., poll_id: _Optional[int] = ...) -> None: ...

class Message(_message.Message):
    __slots__ = ("document_message", "json_message", "service_message", "sticker_message", "template_message", "text_message", "poll_message")
    DOCUMENT_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    JSON_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    SERVICE_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    STICKER_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    TEMPLATE_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    TEXT_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    POLL_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    document_message: DocumentMessage
    json_message: JsonMessage
    service_message: ServiceMessage
    sticker_message: StickerMessage
    template_message: TemplateMessage
    text_message: TextMessage
    poll_message: PollMessage
    def __init__(self, document_message: _Optional[_Union[DocumentMessage, _Mapping]] = ..., json_message: _Optional[_Union[JsonMessage, _Mapping]] = ..., service_message: _Optional[_Union[ServiceMessage, _Mapping]] = ..., sticker_message: _Optional[_Union[StickerMessage, _Mapping]] = ..., template_message: _Optional[_Union[TemplateMessage, _Mapping]] = ..., text_message: _Optional[_Union[TextMessage, _Mapping]] = ..., poll_message: _Optional[_Union[PollMessage, _Mapping]] = ...) -> None: ...

class DeleteDates(_message.Message):
    __slots__ = ("dates",)
    DATES_FIELD_NUMBER: _ClassVar[int]
    dates: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, dates: _Optional[_Iterable[int]] = ...) -> None: ...

class MessageId(_message.Message):
    __slots__ = ("date", "rid", "seq")
    DATE_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    SEQ_FIELD_NUMBER: _ClassVar[int]
    date: int
    rid: int
    seq: int
    def __init__(self, date: _Optional[int] = ..., rid: _Optional[int] = ..., seq: _Optional[int] = ...) -> None: ...

class MessageAttributes(_message.Message):
    __slots__ = ("is_mentioned", "is_highlighted", "is_notified", "is_only_for_you")
    IS_MENTIONED_FIELD_NUMBER: _ClassVar[int]
    IS_HIGHLIGHTED_FIELD_NUMBER: _ClassVar[int]
    IS_NOTIFIED_FIELD_NUMBER: _ClassVar[int]
    IS_ONLY_FOR_YOU_FIELD_NUMBER: _ClassVar[int]
    is_mentioned: bool
    is_highlighted: bool
    is_notified: bool
    is_only_for_you: bool
    def __init__(self, is_mentioned: bool = ..., is_highlighted: bool = ..., is_notified: bool = ..., is_only_for_you: bool = ...) -> None: ...

class Replies(_message.Message):
    __slots__ = ("replies_count", "recent_repliers", "last_message")
    REPLIES_COUNT_FIELD_NUMBER: _ClassVar[int]
    RECENT_REPLIERS_FIELD_NUMBER: _ClassVar[int]
    LAST_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    replies_count: int
    recent_repliers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.UserOutPeer]
    last_message: MessageId
    def __init__(self, replies_count: _Optional[int] = ..., recent_repliers: _Optional[_Iterable[_Union[_peers_pb2.UserOutPeer, _Mapping]]] = ..., last_message: _Optional[_Union[MessageId, _Mapping]] = ...) -> None: ...

class MessageReaction(_message.Message):
    __slots__ = ("users", "code", "cardinality")
    USERS_FIELD_NUMBER: _ClassVar[int]
    CODE_FIELD_NUMBER: _ClassVar[int]
    CARDINALITY_FIELD_NUMBER: _ClassVar[int]
    users: _containers.RepeatedScalarFieldContainer[int]
    code: str
    cardinality: _collections_pb2.Int64Value
    def __init__(self, users: _Optional[_Iterable[int]] = ..., code: _Optional[str] = ..., cardinality: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ...) -> None: ...

class QuotedMessage(_message.Message):
    __slots__ = ("message_id", "public_group_id", "sender_user_id", "message_date", "quoted_message_content", "quoted_peer", "story", "author_sign")
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    PUBLIC_GROUP_ID_FIELD_NUMBER: _ClassVar[int]
    SENDER_USER_ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_DATE_FIELD_NUMBER: _ClassVar[int]
    QUOTED_MESSAGE_CONTENT_FIELD_NUMBER: _ClassVar[int]
    QUOTED_PEER_FIELD_NUMBER: _ClassVar[int]
    STORY_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_SIGN_FIELD_NUMBER: _ClassVar[int]
    message_id: _collections_pb2.Int64Value
    public_group_id: _collections_pb2.Int32Value
    sender_user_id: int
    message_date: int
    quoted_message_content: Message
    quoted_peer: _peers_pb2.OutPeer
    story: StoryReference
    author_sign: _collections_pb2.StringValue
    def __init__(self, message_id: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ..., public_group_id: _Optional[_Union[_collections_pb2.Int32Value, _Mapping]] = ..., sender_user_id: _Optional[int] = ..., message_date: _Optional[int] = ..., quoted_message_content: _Optional[_Union[Message, _Mapping]] = ..., quoted_peer: _Optional[_Union[_peers_pb2.OutPeer, _Mapping]] = ..., story: _Optional[_Union[StoryReference, _Mapping]] = ..., author_sign: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ...) -> None: ...

class MessageContainer(_message.Message):
    __slots__ = ("sender_uid", "rid", "date", "message", "state", "reactions", "attribute", "quoted_message", "seq", "previous_message_id", "next_message_id", "edited_at", "editor_user_id", "grouped_id", "has_comment", "replies", "reply_to_top_id", "author_sign")
    SENDER_UID_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    REACTIONS_FIELD_NUMBER: _ClassVar[int]
    ATTRIBUTE_FIELD_NUMBER: _ClassVar[int]
    QUOTED_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    SEQ_FIELD_NUMBER: _ClassVar[int]
    PREVIOUS_MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    NEXT_MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    EDITED_AT_FIELD_NUMBER: _ClassVar[int]
    EDITOR_USER_ID_FIELD_NUMBER: _ClassVar[int]
    GROUPED_ID_FIELD_NUMBER: _ClassVar[int]
    HAS_COMMENT_FIELD_NUMBER: _ClassVar[int]
    REPLIES_FIELD_NUMBER: _ClassVar[int]
    REPLY_TO_TOP_ID_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_SIGN_FIELD_NUMBER: _ClassVar[int]
    sender_uid: int
    rid: int
    date: int
    message: Message
    state: int
    reactions: _containers.RepeatedCompositeFieldContainer[MessageReaction]
    attribute: MessageAttributes
    quoted_message: QuotedMessage
    seq: _collections_pb2.Int64Value
    previous_message_id: MessageId
    next_message_id: MessageId
    edited_at: _collections_pb2.Int64Value
    editor_user_id: _collections_pb2.Int32Value
    grouped_id: _collections_pb2.Int64Value
    has_comment: bool
    replies: Replies
    reply_to_top_id: MessageId
    author_sign: _collections_pb2.StringValue
    def __init__(self, sender_uid: _Optional[int] = ..., rid: _Optional[int] = ..., date: _Optional[int] = ..., message: _Optional[_Union[Message, _Mapping]] = ..., state: _Optional[int] = ..., reactions: _Optional[_Iterable[_Union[MessageReaction, _Mapping]]] = ..., attribute: _Optional[_Union[MessageAttributes, _Mapping]] = ..., quoted_message: _Optional[_Union[QuotedMessage, _Mapping]] = ..., seq: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ..., previous_message_id: _Optional[_Union[MessageId, _Mapping]] = ..., next_message_id: _Optional[_Union[MessageId, _Mapping]] = ..., edited_at: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ..., editor_user_id: _Optional[_Union[_collections_pb2.Int32Value, _Mapping]] = ..., grouped_id: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ..., has_comment: bool = ..., replies: _Optional[_Union[Replies, _Mapping]] = ..., reply_to_top_id: _Optional[_Union[MessageId, _Mapping]] = ..., author_sign: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ...) -> None: ...

class MessagesViews(_message.Message):
    __slots__ = ("mid", "views")
    MID_FIELD_NUMBER: _ClassVar[int]
    VIEWS_FIELD_NUMBER: _ClassVar[int]
    mid: MessageId
    views: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, mid: _Optional[_Union[MessageId, _Mapping]] = ..., views: _Optional[_Iterable[int]] = ...) -> None: ...

class HistoryMessageIdentifier(_message.Message):
    __slots__ = ("peer", "random_id", "date")
    PEER_FIELD_NUMBER: _ClassVar[int]
    RANDOM_ID_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.OutPeer
    random_id: int
    date: int
    def __init__(self, peer: _Optional[_Union[_peers_pb2.OutPeer, _Mapping]] = ..., random_id: _Optional[int] = ..., date: _Optional[int] = ...) -> None: ...

class SingleMedia(_message.Message):
    __slots__ = ("random_id", "media")
    RANDOM_ID_FIELD_NUMBER: _ClassVar[int]
    MEDIA_FIELD_NUMBER: _ClassVar[int]
    random_id: int
    media: DocumentMessage
    def __init__(self, random_id: _Optional[int] = ..., media: _Optional[_Union[DocumentMessage, _Mapping]] = ...) -> None: ...

class Dialog(_message.Message):
    __slots__ = ("peer", "unread_count", "sort_date", "sender_uid", "rid", "date", "message", "state", "first_unread_date", "attributes", "ex_info", "is_message_forwarded", "unread_mentions", "unread_reactions", "marked_as_unread", "is_mute", "ex_peer", "topics", "topics_view")
    PEER_FIELD_NUMBER: _ClassVar[int]
    UNREAD_COUNT_FIELD_NUMBER: _ClassVar[int]
    SORT_DATE_FIELD_NUMBER: _ClassVar[int]
    SENDER_UID_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    FIRST_UNREAD_DATE_FIELD_NUMBER: _ClassVar[int]
    ATTRIBUTES_FIELD_NUMBER: _ClassVar[int]
    EX_INFO_FIELD_NUMBER: _ClassVar[int]
    IS_MESSAGE_FORWARDED_FIELD_NUMBER: _ClassVar[int]
    UNREAD_MENTIONS_FIELD_NUMBER: _ClassVar[int]
    UNREAD_REACTIONS_FIELD_NUMBER: _ClassVar[int]
    MARKED_AS_UNREAD_FIELD_NUMBER: _ClassVar[int]
    IS_MUTE_FIELD_NUMBER: _ClassVar[int]
    EX_PEER_FIELD_NUMBER: _ClassVar[int]
    TOPICS_FIELD_NUMBER: _ClassVar[int]
    TOPICS_VIEW_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.Peer
    unread_count: int
    sort_date: int
    sender_uid: int
    rid: int
    date: int
    message: Message
    state: int
    first_unread_date: _collections_pb2.Int64Value
    attributes: MessageAttributes
    ex_info: _peers_pb2.ExInfo
    is_message_forwarded: bool
    unread_mentions: _containers.RepeatedCompositeFieldContainer[MessageId]
    unread_reactions: _containers.RepeatedCompositeFieldContainer[MessageId]
    marked_as_unread: bool
    is_mute: bool
    ex_peer: _peers_pb2.ExPeer
    topics: _containers.RepeatedCompositeFieldContainer[Topic]
    topics_view: _enums_pb2.TopicsView
    def __init__(self, peer: _Optional[_Union[_peers_pb2.Peer, _Mapping]] = ..., unread_count: _Optional[int] = ..., sort_date: _Optional[int] = ..., sender_uid: _Optional[int] = ..., rid: _Optional[int] = ..., date: _Optional[int] = ..., message: _Optional[_Union[Message, _Mapping]] = ..., state: _Optional[int] = ..., first_unread_date: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ..., attributes: _Optional[_Union[MessageAttributes, _Mapping]] = ..., ex_info: _Optional[_Union[_peers_pb2.ExInfo, _Mapping]] = ..., is_message_forwarded: bool = ..., unread_mentions: _Optional[_Iterable[_Union[MessageId, _Mapping]]] = ..., unread_reactions: _Optional[_Iterable[_Union[MessageId, _Mapping]]] = ..., marked_as_unread: bool = ..., is_mute: bool = ..., ex_peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ..., topics: _Optional[_Iterable[_Union[Topic, _Mapping]]] = ..., topics_view: _Optional[_Union[_enums_pb2.TopicsView, str]] = ...) -> None: ...

class StoryReference(_message.Message):
    __slots__ = ("story_id", "owner")
    STORY_ID_FIELD_NUMBER: _ClassVar[int]
    OWNER_FIELD_NUMBER: _ClassVar[int]
    story_id: str
    owner: _peers_pb2.OutExPeer
    def __init__(self, story_id: _Optional[str] = ..., owner: _Optional[_Union[_peers_pb2.OutExPeer, _Mapping]] = ...) -> None: ...

class MessageOutReference(_message.Message):
    __slots__ = ("peer", "rid", "date", "seq", "story")
    PEER_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    SEQ_FIELD_NUMBER: _ClassVar[int]
    STORY_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.OutPeer
    rid: int
    date: _collections_pb2.Int64Value
    seq: _collections_pb2.Int64Value
    story: StoryReference
    def __init__(self, peer: _Optional[_Union[_peers_pb2.OutPeer, _Mapping]] = ..., rid: _Optional[int] = ..., date: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ..., seq: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ..., story: _Optional[_Union[StoryReference, _Mapping]] = ...) -> None: ...

class GroupWelcomeMessage(_message.Message):
    __slots__ = ("rid", "created_at", "message")
    RID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    rid: int
    created_at: int
    message: Message
    def __init__(self, rid: _Optional[int] = ..., created_at: _Optional[int] = ..., message: _Optional[_Union[Message, _Mapping]] = ...) -> None: ...

class CategoryInfo(_message.Message):
    __slots__ = ("id", "title", "hashtags")
    ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    HASHTAGS_FIELD_NUMBER: _ClassVar[int]
    id: int
    title: str
    hashtags: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[int] = ..., title: _Optional[str] = ..., hashtags: _Optional[_Iterable[str]] = ...) -> None: ...

class MessageCategory(_message.Message):
    __slots__ = ("category_info", "search_params")
    CATEGORY_INFO_FIELD_NUMBER: _ClassVar[int]
    SEARCH_PARAMS_FIELD_NUMBER: _ClassVar[int]
    category_info: CategoryInfo
    search_params: bytes
    def __init__(self, category_info: _Optional[_Union[CategoryInfo, _Mapping]] = ..., search_params: _Optional[bytes] = ...) -> None: ...

class UserReaction(_message.Message):
    __slots__ = ("user_id", "code", "reaction_time")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    CODE_FIELD_NUMBER: _ClassVar[int]
    REACTION_TIME_FIELD_NUMBER: _ClassVar[int]
    user_id: int
    code: str
    reaction_time: int
    def __init__(self, user_id: _Optional[int] = ..., code: _Optional[str] = ..., reaction_time: _Optional[int] = ...) -> None: ...

class ReactionContainer(_message.Message):
    __slots__ = ("rid", "date", "reactions")
    RID_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    REACTIONS_FIELD_NUMBER: _ClassVar[int]
    rid: int
    date: int
    reactions: _containers.RepeatedCompositeFieldContainer[MessageReaction]
    def __init__(self, rid: _Optional[int] = ..., date: _Optional[int] = ..., reactions: _Optional[_Iterable[_Union[MessageReaction, _Mapping]]] = ...) -> None: ...

class PeerInfo(_message.Message):
    __slots__ = ("peer", "last_message_date")
    PEER_FIELD_NUMBER: _ClassVar[int]
    LAST_MESSAGE_DATE_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.ExPeer
    last_message_date: int
    def __init__(self, peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ..., last_message_date: _Optional[int] = ...) -> None: ...

class Topic(_message.Message):
    __slots__ = ("topic_id", "title", "last_msg_date", "last_msg_rid", "message", "state", "is_message_forwarded", "sender_uid", "first_unread_date", "emoji", "unread_count", "creator_uid", "closed_at", "unread_mentions", "unread_reactions", "is_pinned")
    TOPIC_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    LAST_MSG_DATE_FIELD_NUMBER: _ClassVar[int]
    LAST_MSG_RID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    IS_MESSAGE_FORWARDED_FIELD_NUMBER: _ClassVar[int]
    SENDER_UID_FIELD_NUMBER: _ClassVar[int]
    FIRST_UNREAD_DATE_FIELD_NUMBER: _ClassVar[int]
    EMOJI_FIELD_NUMBER: _ClassVar[int]
    UNREAD_COUNT_FIELD_NUMBER: _ClassVar[int]
    CREATOR_UID_FIELD_NUMBER: _ClassVar[int]
    CLOSED_AT_FIELD_NUMBER: _ClassVar[int]
    UNREAD_MENTIONS_FIELD_NUMBER: _ClassVar[int]
    UNREAD_REACTIONS_FIELD_NUMBER: _ClassVar[int]
    IS_PINNED_FIELD_NUMBER: _ClassVar[int]
    topic_id: MessageId
    title: str
    last_msg_date: int
    last_msg_rid: int
    message: Message
    state: _enums_pb2.TopicState
    is_message_forwarded: bool
    sender_uid: int
    first_unread_date: _collections_pb2.Int64Value
    emoji: str
    unread_count: int
    creator_uid: int
    closed_at: int
    unread_mentions: _containers.RepeatedCompositeFieldContainer[MessageId]
    unread_reactions: _containers.RepeatedCompositeFieldContainer[MessageId]
    is_pinned: bool
    def __init__(self, topic_id: _Optional[_Union[MessageId, _Mapping]] = ..., title: _Optional[str] = ..., last_msg_date: _Optional[int] = ..., last_msg_rid: _Optional[int] = ..., message: _Optional[_Union[Message, _Mapping]] = ..., state: _Optional[_Union[_enums_pb2.TopicState, str]] = ..., is_message_forwarded: bool = ..., sender_uid: _Optional[int] = ..., first_unread_date: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ..., emoji: _Optional[str] = ..., unread_count: _Optional[int] = ..., creator_uid: _Optional[int] = ..., closed_at: _Optional[int] = ..., unread_mentions: _Optional[_Iterable[_Union[MessageId, _Mapping]]] = ..., unread_reactions: _Optional[_Iterable[_Union[MessageId, _Mapping]]] = ..., is_pinned: bool = ...) -> None: ...

class DialogShort(_message.Message):
    __slots__ = ("peer", "counter", "date", "ex_info", "first_unread_date", "marked_as_unread", "ex_peer")
    PEER_FIELD_NUMBER: _ClassVar[int]
    COUNTER_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    EX_INFO_FIELD_NUMBER: _ClassVar[int]
    FIRST_UNREAD_DATE_FIELD_NUMBER: _ClassVar[int]
    MARKED_AS_UNREAD_FIELD_NUMBER: _ClassVar[int]
    EX_PEER_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.Peer
    counter: int
    date: int
    ex_info: _peers_pb2.ExInfo
    first_unread_date: _collections_pb2.Int64Value
    marked_as_unread: _collections_pb2.BoolValue
    ex_peer: _peers_pb2.ExPeer
    def __init__(self, peer: _Optional[_Union[_peers_pb2.Peer, _Mapping]] = ..., counter: _Optional[int] = ..., date: _Optional[int] = ..., ex_info: _Optional[_Union[_peers_pb2.ExInfo, _Mapping]] = ..., first_unread_date: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ..., marked_as_unread: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., ex_peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ...) -> None: ...

class DialogGroup(_message.Message):
    __slots__ = ("title", "key", "dialogs")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    KEY_FIELD_NUMBER: _ClassVar[int]
    DIALOGS_FIELD_NUMBER: _ClassVar[int]
    title: str
    key: str
    dialogs: _containers.RepeatedCompositeFieldContainer[DialogShort]
    def __init__(self, title: _Optional[str] = ..., key: _Optional[str] = ..., dialogs: _Optional[_Iterable[_Union[DialogShort, _Mapping]]] = ...) -> None: ...

class Folder(_message.Message):
    __slots__ = ("id", "name", "peers", "unread_peers", "is_reserved")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    PEERS_FIELD_NUMBER: _ClassVar[int]
    UNREAD_PEERS_FIELD_NUMBER: _ClassVar[int]
    IS_RESERVED_FIELD_NUMBER: _ClassVar[int]
    id: int
    name: str
    peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.ExPeer]
    unread_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.ExPeer]
    is_reserved: bool
    def __init__(self, id: _Optional[int] = ..., name: _Optional[str] = ..., peers: _Optional[_Iterable[_Union[_peers_pb2.ExPeer, _Mapping]]] = ..., unread_peers: _Optional[_Iterable[_Union[_peers_pb2.ExPeer, _Mapping]]] = ..., is_reserved: bool = ...) -> None: ...

class UnreadPeer(_message.Message):
    __slots__ = ("peer", "last_message_date", "is_muted", "marked_as_unread")
    PEER_FIELD_NUMBER: _ClassVar[int]
    LAST_MESSAGE_DATE_FIELD_NUMBER: _ClassVar[int]
    IS_MUTED_FIELD_NUMBER: _ClassVar[int]
    MARKED_AS_UNREAD_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.ExPeer
    last_message_date: int
    is_muted: bool
    marked_as_unread: bool
    def __init__(self, peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ..., last_message_date: _Optional[int] = ..., is_muted: bool = ..., marked_as_unread: bool = ...) -> None: ...

class RepliesContainer(_message.Message):
    __slots__ = ("rid", "date", "replies_info")
    RID_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    REPLIES_INFO_FIELD_NUMBER: _ClassVar[int]
    rid: int
    date: int
    replies_info: Replies
    def __init__(self, rid: _Optional[int] = ..., date: _Optional[int] = ..., replies_info: _Optional[_Union[Replies, _Mapping]] = ...) -> None: ...
