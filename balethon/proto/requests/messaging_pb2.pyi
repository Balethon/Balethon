from ..structs import peers_pb2 as _peers_pb2
from ..structs import messaging_pb2 as _messaging_pb2
from ..structs import collections_pb2 as _collections_pb2
from .. import enums_pb2 as _enums_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SendMessage(_message.Message):
    __slots__ = ("peer", "rid", "message", "quoted_message_reference", "ex_peer", "thread_id", "receive_full_message_update")
    PEER_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    QUOTED_MESSAGE_REFERENCE_FIELD_NUMBER: _ClassVar[int]
    EX_PEER_FIELD_NUMBER: _ClassVar[int]
    THREAD_ID_FIELD_NUMBER: _ClassVar[int]
    RECEIVE_FULL_MESSAGE_UPDATE_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.Peer
    rid: int
    message: _messaging_pb2.Message
    quoted_message_reference: _messaging_pb2.MessageOutReference
    ex_peer: _peers_pb2.Peer
    thread_id: _messaging_pb2.MessageId
    receive_full_message_update: _collections_pb2.BoolValue
    def __init__(self, peer: _Optional[_Union[_peers_pb2.Peer, _Mapping]] = ..., rid: _Optional[int] = ..., message: _Optional[_Union[_messaging_pb2.Message, _Mapping]] = ..., quoted_message_reference: _Optional[_Union[_messaging_pb2.MessageOutReference, _Mapping]] = ..., ex_peer: _Optional[_Union[_peers_pb2.Peer, _Mapping]] = ..., thread_id: _Optional[_Union[_messaging_pb2.MessageId, _Mapping]] = ..., receive_full_message_update: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ...) -> None: ...

class UpdateMessage(_message.Message):
    __slots__ = ("peer", "rid", "updated_message")
    PEER_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    UPDATED_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.Peer
    rid: int
    updated_message: _messaging_pb2.Message
    def __init__(self, peer: _Optional[_Union[_peers_pb2.Peer, _Mapping]] = ..., rid: _Optional[int] = ..., updated_message: _Optional[_Union[_messaging_pb2.Message, _Mapping]] = ...) -> None: ...

class DeleteMessage(_message.Message):
    __slots__ = ("peer", "rids", "dates", "just_mine")
    PEER_FIELD_NUMBER: _ClassVar[int]
    RIDS_FIELD_NUMBER: _ClassVar[int]
    DATES_FIELD_NUMBER: _ClassVar[int]
    JUST_MINE_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.Peer
    rids: _containers.RepeatedScalarFieldContainer[int]
    dates: _messaging_pb2.DeleteDates
    just_mine: bool
    def __init__(self, peer: _Optional[_Union[_peers_pb2.Peer, _Mapping]] = ..., rids: _Optional[_Iterable[int]] = ..., dates: _Optional[_Union[_messaging_pb2.DeleteDates, _Mapping]] = ..., just_mine: bool = ...) -> None: ...

class ForwardMessages(_message.Message):
    __slots__ = ("peer", "rid", "forwarded_messages", "grouped_id", "hide_sender", "thread_id")
    PEER_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    FORWARDED_MESSAGES_FIELD_NUMBER: _ClassVar[int]
    GROUPED_ID_FIELD_NUMBER: _ClassVar[int]
    HIDE_SENDER_FIELD_NUMBER: _ClassVar[int]
    THREAD_ID_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.Peer
    rid: _containers.RepeatedScalarFieldContainer[int]
    forwarded_messages: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.HistoryMessageIdentifier]
    grouped_id: _collections_pb2.Int64Value
    hide_sender: bool
    thread_id: _messaging_pb2.MessageId
    def __init__(self, peer: _Optional[_Union[_peers_pb2.Peer, _Mapping]] = ..., rid: _Optional[_Iterable[int]] = ..., forwarded_messages: _Optional[_Iterable[_Union[_messaging_pb2.HistoryMessageIdentifier, _Mapping]]] = ..., grouped_id: _Optional[_Union[_collections_pb2.Int64Value, _Mapping]] = ..., hide_sender: bool = ..., thread_id: _Optional[_Union[_messaging_pb2.MessageId, _Mapping]] = ...) -> None: ...

class LoadHistory(_message.Message):
    __slots__ = ("peer", "date", "load_mode", "limit", "optimizations")
    PEER_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    LOAD_MODE_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    OPTIMIZATIONS_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.Peer
    date: int
    load_mode: int
    limit: int
    optimizations: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, peer: _Optional[_Union[_peers_pb2.Peer, _Mapping]] = ..., date: _Optional[int] = ..., load_mode: _Optional[int] = ..., limit: _Optional[int] = ..., optimizations: _Optional[_Iterable[int]] = ...) -> None: ...

class PinMessages(_message.Message):
    __slots__ = ("peer", "message_id", "just_mine")
    PEER_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    JUST_MINE_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.Peer
    message_id: _messaging_pb2.MessageId
    just_mine: bool
    def __init__(self, peer: _Optional[_Union[_peers_pb2.Peer, _Mapping]] = ..., message_id: _Optional[_Union[_messaging_pb2.MessageId, _Mapping]] = ..., just_mine: bool = ...) -> None: ...

class UnPinMessages(_message.Message):
    __slots__ = ("peer", "message_ids", "all")
    PEER_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_IDS_FIELD_NUMBER: _ClassVar[int]
    ALL_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.ExPeer
    message_ids: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.MessageId]
    all: bool
    def __init__(self, peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ..., message_ids: _Optional[_Iterable[_Union[_messaging_pb2.MessageId, _Mapping]]] = ..., all: bool = ...) -> None: ...

class LoadPinnedMessages(_message.Message):
    __slots__ = ("peer",)
    PEER_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.ExPeer
    def __init__(self, peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ...) -> None: ...

class SendMultiMediaMessage(_message.Message):
    __slots__ = ("peer", "multi_media", "replied_message", "grouped_id", "thread_id")
    PEER_FIELD_NUMBER: _ClassVar[int]
    MULTI_MEDIA_FIELD_NUMBER: _ClassVar[int]
    REPLIED_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    GROUPED_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ID_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.ExPeer
    multi_media: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.SingleMedia]
    replied_message: _messaging_pb2.MessageOutReference
    grouped_id: int
    thread_id: _messaging_pb2.MessageId
    def __init__(self, peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ..., multi_media: _Optional[_Iterable[_Union[_messaging_pb2.SingleMedia, _Mapping]]] = ..., replied_message: _Optional[_Union[_messaging_pb2.MessageOutReference, _Mapping]] = ..., grouped_id: _Optional[int] = ..., thread_id: _Optional[_Union[_messaging_pb2.MessageId, _Mapping]] = ...) -> None: ...

class LoadDialogs(_message.Message):
    __slots__ = ("min_date", "limit", "optimizations", "dialog_type", "exclude_pinned_dialogs", "archive_filter")
    MIN_DATE_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    OPTIMIZATIONS_FIELD_NUMBER: _ClassVar[int]
    DIALOG_TYPE_FIELD_NUMBER: _ClassVar[int]
    EXCLUDE_PINNED_DIALOGS_FIELD_NUMBER: _ClassVar[int]
    ARCHIVE_FILTER_FIELD_NUMBER: _ClassVar[int]
    min_date: int
    limit: int
    optimizations: _containers.RepeatedScalarFieldContainer[int]
    dialog_type: int
    exclude_pinned_dialogs: bool
    archive_filter: int
    def __init__(self, min_date: _Optional[int] = ..., limit: _Optional[int] = ..., optimizations: _Optional[_Iterable[int]] = ..., dialog_type: _Optional[int] = ..., exclude_pinned_dialogs: bool = ..., archive_filter: _Optional[int] = ...) -> None: ...

class LoadPeers(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class LoadPeerDialogs(_message.Message):
    __slots__ = ("peers",)
    PEERS_FIELD_NUMBER: _ClassVar[int]
    peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.OutPeer]
    def __init__(self, peers: _Optional[_Iterable[_Union[_peers_pb2.OutPeer, _Mapping]]] = ...) -> None: ...

class CreateTopic(_message.Message):
    __slots__ = ("ex_peer", "title", "rid", "emoji")
    EX_PEER_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    EMOJI_FIELD_NUMBER: _ClassVar[int]
    ex_peer: _peers_pb2.ExPeer
    title: str
    rid: int
    emoji: str
    def __init__(self, ex_peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ..., title: _Optional[str] = ..., rid: _Optional[int] = ..., emoji: _Optional[str] = ...) -> None: ...

class GetTopics(_message.Message):
    __slots__ = ("ex_peer", "min_date", "limit")
    EX_PEER_FIELD_NUMBER: _ClassVar[int]
    MIN_DATE_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    ex_peer: _peers_pb2.ExPeer
    min_date: int
    limit: int
    def __init__(self, ex_peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ..., min_date: _Optional[int] = ..., limit: _Optional[int] = ...) -> None: ...

class EditTopic(_message.Message):
    __slots__ = ("ex_peer", "topic_id", "title", "emoji", "state", "rid")
    EX_PEER_FIELD_NUMBER: _ClassVar[int]
    TOPIC_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    EMOJI_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    RID_FIELD_NUMBER: _ClassVar[int]
    ex_peer: _peers_pb2.ExPeer
    topic_id: _messaging_pb2.MessageId
    title: str
    emoji: str
    state: _enums_pb2.TopicState
    rid: int
    def __init__(self, ex_peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ..., topic_id: _Optional[_Union[_messaging_pb2.MessageId, _Mapping]] = ..., title: _Optional[str] = ..., emoji: _Optional[str] = ..., state: _Optional[_Union[_enums_pb2.TopicState, str]] = ..., rid: _Optional[int] = ...) -> None: ...

class DeleteTopic(_message.Message):
    __slots__ = ("ex_peer", "topic_id")
    EX_PEER_FIELD_NUMBER: _ClassVar[int]
    TOPIC_ID_FIELD_NUMBER: _ClassVar[int]
    ex_peer: _peers_pb2.ExPeer
    topic_id: _messaging_pb2.MessageId
    def __init__(self, ex_peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ..., topic_id: _Optional[_Union[_messaging_pb2.MessageId, _Mapping]] = ...) -> None: ...

class PinTopics(_message.Message):
    __slots__ = ("ex_peer", "topic_ids")
    EX_PEER_FIELD_NUMBER: _ClassVar[int]
    TOPIC_IDS_FIELD_NUMBER: _ClassVar[int]
    ex_peer: _peers_pb2.ExPeer
    topic_ids: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.MessageId]
    def __init__(self, ex_peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ..., topic_ids: _Optional[_Iterable[_Union[_messaging_pb2.MessageId, _Mapping]]] = ...) -> None: ...

class UnpinTopics(_message.Message):
    __slots__ = ("ex_peer", "topic_ids")
    EX_PEER_FIELD_NUMBER: _ClassVar[int]
    TOPIC_IDS_FIELD_NUMBER: _ClassVar[int]
    ex_peer: _peers_pb2.ExPeer
    topic_ids: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.MessageId]
    def __init__(self, ex_peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ..., topic_ids: _Optional[_Iterable[_Union[_messaging_pb2.MessageId, _Mapping]]] = ...) -> None: ...

class GetTopicByID(_message.Message):
    __slots__ = ("ex_peer", "topic_id")
    EX_PEER_FIELD_NUMBER: _ClassVar[int]
    TOPIC_ID_FIELD_NUMBER: _ClassVar[int]
    ex_peer: _peers_pb2.ExPeer
    topic_id: _messaging_pb2.MessageId
    def __init__(self, ex_peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ..., topic_id: _Optional[_Union[_messaging_pb2.MessageId, _Mapping]] = ...) -> None: ...

class SetTopicsView(_message.Message):
    __slots__ = ("ex_peer", "topics_view")
    EX_PEER_FIELD_NUMBER: _ClassVar[int]
    TOPICS_VIEW_FIELD_NUMBER: _ClassVar[int]
    ex_peer: _peers_pb2.ExPeer
    topics_view: _enums_pb2.TopicsView
    def __init__(self, ex_peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ..., topics_view: _Optional[_Union[_enums_pb2.TopicsView, str]] = ...) -> None: ...

class ClearTopic(_message.Message):
    __slots__ = ("ex_peer", "topic_id")
    EX_PEER_FIELD_NUMBER: _ClassVar[int]
    TOPIC_ID_FIELD_NUMBER: _ClassVar[int]
    ex_peer: _peers_pb2.ExPeer
    topic_id: _messaging_pb2.MessageId
    def __init__(self, ex_peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ..., topic_id: _Optional[_Union[_messaging_pb2.MessageId, _Mapping]] = ...) -> None: ...

class ReorderPinnedTopics(_message.Message):
    __slots__ = ("ex_peer", "topic_ids")
    EX_PEER_FIELD_NUMBER: _ClassVar[int]
    TOPIC_IDS_FIELD_NUMBER: _ClassVar[int]
    ex_peer: _peers_pb2.ExPeer
    topic_ids: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.MessageId]
    def __init__(self, ex_peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ..., topic_ids: _Optional[_Iterable[_Union[_messaging_pb2.MessageId, _Mapping]]] = ...) -> None: ...

class MarkDialogsAsUnread(_message.Message):
    __slots__ = ("peers",)
    PEERS_FIELD_NUMBER: _ClassVar[int]
    peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.ExPeer]
    def __init__(self, peers: _Optional[_Iterable[_Union[_peers_pb2.ExPeer, _Mapping]]] = ...) -> None: ...

class PinDialogs(_message.Message):
    __slots__ = ("peers", "folder_id")
    PEERS_FIELD_NUMBER: _ClassVar[int]
    FOLDER_ID_FIELD_NUMBER: _ClassVar[int]
    peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.ExPeer]
    folder_id: int
    def __init__(self, peers: _Optional[_Iterable[_Union[_peers_pb2.ExPeer, _Mapping]]] = ..., folder_id: _Optional[int] = ...) -> None: ...

class UnpinDialogs(_message.Message):
    __slots__ = ("peers", "folder_id")
    PEERS_FIELD_NUMBER: _ClassVar[int]
    FOLDER_ID_FIELD_NUMBER: _ClassVar[int]
    peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.ExPeer]
    folder_id: int
    def __init__(self, peers: _Optional[_Iterable[_Union[_peers_pb2.ExPeer, _Mapping]]] = ..., folder_id: _Optional[int] = ...) -> None: ...

class LoadPinnedDialogs(_message.Message):
    __slots__ = ("folder_id",)
    FOLDER_ID_FIELD_NUMBER: _ClassVar[int]
    folder_id: int
    def __init__(self, folder_id: _Optional[int] = ...) -> None: ...

class LoadGroupedDialogs(_message.Message):
    __slots__ = ("optimizations", "archive_filter")
    OPTIMIZATIONS_FIELD_NUMBER: _ClassVar[int]
    ARCHIVE_FILTER_FIELD_NUMBER: _ClassVar[int]
    optimizations: _containers.RepeatedScalarFieldContainer[_enums_pb2.UpdateOptimization]
    archive_filter: _enums_pb2.ArchiveFilter
    def __init__(self, optimizations: _Optional[_Iterable[_Union[_enums_pb2.UpdateOptimization, str]]] = ..., archive_filter: _Optional[_Union[_enums_pb2.ArchiveFilter, str]] = ...) -> None: ...

class ReorderPinnedDialogs(_message.Message):
    __slots__ = ("peers", "folder_id")
    PEERS_FIELD_NUMBER: _ClassVar[int]
    FOLDER_ID_FIELD_NUMBER: _ClassVar[int]
    peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.ExPeer]
    folder_id: int
    def __init__(self, peers: _Optional[_Iterable[_Union[_peers_pb2.ExPeer, _Mapping]]] = ..., folder_id: _Optional[int] = ...) -> None: ...

class ArchiveDialogs(_message.Message):
    __slots__ = ("ex_peers",)
    EX_PEERS_FIELD_NUMBER: _ClassVar[int]
    ex_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.ExPeer]
    def __init__(self, ex_peers: _Optional[_Iterable[_Union[_peers_pb2.ExPeer, _Mapping]]] = ...) -> None: ...

class UnArchiveDialogs(_message.Message):
    __slots__ = ("ex_peers",)
    EX_PEERS_FIELD_NUMBER: _ClassVar[int]
    ex_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.ExPeer]
    def __init__(self, ex_peers: _Optional[_Iterable[_Union[_peers_pb2.ExPeer, _Mapping]]] = ...) -> None: ...

class LoadArchived(_message.Message):
    __slots__ = ("next_offset", "limit", "optimizations")
    NEXT_OFFSET_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    OPTIMIZATIONS_FIELD_NUMBER: _ClassVar[int]
    next_offset: _collections_pb2.BytesValue
    limit: int
    optimizations: _containers.RepeatedScalarFieldContainer[_enums_pb2.UpdateOptimization]
    def __init__(self, next_offset: _Optional[_Union[_collections_pb2.BytesValue, _Mapping]] = ..., limit: _Optional[int] = ..., optimizations: _Optional[_Iterable[_Union[_enums_pb2.UpdateOptimization, str]]] = ...) -> None: ...

class MarkDialogsAsRead(_message.Message):
    __slots__ = ("peers",)
    PEERS_FIELD_NUMBER: _ClassVar[int]
    peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.ExPeer]
    def __init__(self, peers: _Optional[_Iterable[_Union[_peers_pb2.ExPeer, _Mapping]]] = ...) -> None: ...

class LoadFolderDialogs(_message.Message):
    __slots__ = ("min_date", "limit", "folder_id", "archive_filter")
    MIN_DATE_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    FOLDER_ID_FIELD_NUMBER: _ClassVar[int]
    ARCHIVE_FILTER_FIELD_NUMBER: _ClassVar[int]
    min_date: int
    limit: int
    folder_id: int
    archive_filter: _enums_pb2.ArchiveFilter
    def __init__(self, min_date: _Optional[int] = ..., limit: _Optional[int] = ..., folder_id: _Optional[int] = ..., archive_filter: _Optional[_Union[_enums_pb2.ArchiveFilter, str]] = ...) -> None: ...

class LoadFolders(_message.Message):
    __slots__ = ("include_muted_unread_peers", "is_new_user")
    INCLUDE_MUTED_UNREAD_PEERS_FIELD_NUMBER: _ClassVar[int]
    IS_NEW_USER_FIELD_NUMBER: _ClassVar[int]
    include_muted_unread_peers: bool
    is_new_user: bool
    def __init__(self, include_muted_unread_peers: bool = ..., is_new_user: bool = ...) -> None: ...

class CreateFolder(_message.Message):
    __slots__ = ("name", "peers")
    NAME_FIELD_NUMBER: _ClassVar[int]
    PEERS_FIELD_NUMBER: _ClassVar[int]
    name: str
    peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.ExPeer]
    def __init__(self, name: _Optional[str] = ..., peers: _Optional[_Iterable[_Union[_peers_pb2.ExPeer, _Mapping]]] = ...) -> None: ...

class EditFolder(_message.Message):
    __slots__ = ("folder_id", "name", "added_peers", "deleted_peers")
    FOLDER_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ADDED_PEERS_FIELD_NUMBER: _ClassVar[int]
    DELETED_PEERS_FIELD_NUMBER: _ClassVar[int]
    folder_id: int
    name: str
    added_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.ExPeer]
    deleted_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.ExPeer]
    def __init__(self, folder_id: _Optional[int] = ..., name: _Optional[str] = ..., added_peers: _Optional[_Iterable[_Union[_peers_pb2.ExPeer, _Mapping]]] = ..., deleted_peers: _Optional[_Iterable[_Union[_peers_pb2.ExPeer, _Mapping]]] = ...) -> None: ...

class DeleteFolder(_message.Message):
    __slots__ = ("folder_id",)
    FOLDER_ID_FIELD_NUMBER: _ClassVar[int]
    folder_id: int
    def __init__(self, folder_id: _Optional[int] = ...) -> None: ...

class ReorderFolders(_message.Message):
    __slots__ = ("folder_ids",)
    FOLDER_IDS_FIELD_NUMBER: _ClassVar[int]
    folder_ids: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, folder_ids: _Optional[_Iterable[int]] = ...) -> None: ...

class CreateReservedFolder(_message.Message):
    __slots__ = ("folder_id",)
    FOLDER_ID_FIELD_NUMBER: _ClassVar[int]
    folder_id: int
    def __init__(self, folder_id: _Optional[int] = ...) -> None: ...

class CreateThread(_message.Message):
    __slots__ = ("peer", "date", "random_id", "title")
    PEER_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    RANDOM_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.OutExPeer
    date: int
    random_id: int
    title: str
    def __init__(self, peer: _Optional[_Union[_peers_pb2.OutExPeer, _Mapping]] = ..., date: _Optional[int] = ..., random_id: _Optional[int] = ..., title: _Optional[str] = ...) -> None: ...

class DeleteChat(_message.Message):
    __slots__ = ("peer",)
    PEER_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.OutPeer
    def __init__(self, peer: _Optional[_Union[_peers_pb2.OutPeer, _Mapping]] = ...) -> None: ...

class ClearChat(_message.Message):
    __slots__ = ("peer",)
    PEER_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.OutPeer
    def __init__(self, peer: _Optional[_Union[_peers_pb2.OutPeer, _Mapping]] = ...) -> None: ...

class MessageRead(_message.Message):
    __slots__ = ("peer", "date", "ex_peer", "thread_id")
    PEER_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    EX_PEER_FIELD_NUMBER: _ClassVar[int]
    THREAD_ID_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.OutPeer
    date: int
    ex_peer: _peers_pb2.ExPeer
    thread_id: _messaging_pb2.MessageId
    def __init__(self, peer: _Optional[_Union[_peers_pb2.OutPeer, _Mapping]] = ..., date: _Optional[int] = ..., ex_peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ..., thread_id: _Optional[_Union[_messaging_pb2.MessageId, _Mapping]] = ...) -> None: ...

class GetMessagesRepliesInfo(_message.Message):
    __slots__ = ("peer", "mids")
    PEER_FIELD_NUMBER: _ClassVar[int]
    MIDS_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.ExPeer
    mids: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.MessageId]
    def __init__(self, peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ..., mids: _Optional[_Iterable[_Union[_messaging_pb2.MessageId, _Mapping]]] = ...) -> None: ...

class GetDiscussionMessage(_message.Message):
    __slots__ = ("peer", "message_id")
    PEER_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.ExPeer
    message_id: _messaging_pb2.MessageId
    def __init__(self, peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ..., message_id: _Optional[_Union[_messaging_pb2.MessageId, _Mapping]] = ...) -> None: ...

class MessageReceived(_message.Message):
    __slots__ = ("peer", "date")
    PEER_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.OutPeer
    date: int
    def __init__(self, peer: _Optional[_Union[_peers_pb2.OutPeer, _Mapping]] = ..., date: _Optional[int] = ...) -> None: ...

class LoadReplies(_message.Message):
    __slots__ = ("peer", "thread_id", "date", "load_mode", "limit")
    PEER_FIELD_NUMBER: _ClassVar[int]
    THREAD_ID_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    LOAD_MODE_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.ExPeer
    thread_id: _messaging_pb2.MessageId
    date: int
    load_mode: _enums_pb2.ListLoadMode
    limit: int
    def __init__(self, peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ..., thread_id: _Optional[_Union[_messaging_pb2.MessageId, _Mapping]] = ..., date: _Optional[int] = ..., load_mode: _Optional[_Union[_enums_pb2.ListLoadMode, str]] = ..., limit: _Optional[int] = ...) -> None: ...

class MentionRead(_message.Message):
    __slots__ = ("peer", "message_id", "topic_id")
    PEER_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    TOPIC_ID_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.ExPeer
    message_id: _messaging_pb2.MessageId
    topic_id: _messaging_pb2.MessageId
    def __init__(self, peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ..., message_id: _Optional[_Union[_messaging_pb2.MessageId, _Mapping]] = ..., topic_id: _Optional[_Union[_messaging_pb2.MessageId, _Mapping]] = ...) -> None: ...

class FetchProtectedMessage(_message.Message):
    __slots__ = ("peer", "message_id")
    PEER_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.OutExPeer
    message_id: _messaging_pb2.MessageId
    def __init__(self, peer: _Optional[_Union[_peers_pb2.OutExPeer, _Mapping]] = ..., message_id: _Optional[_Union[_messaging_pb2.MessageId, _Mapping]] = ...) -> None: ...
