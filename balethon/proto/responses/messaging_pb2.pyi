from ..structs import messaging_pb2 as _messaging_pb2
from ..structs import groups_pb2 as _groups_pb2
from ..structs import users_pb2 as _users_pb2
from ..structs import peers_pb2 as _peers_pb2
from ..structs import collections_pb2 as _collections_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class LoadHistory(_message.Message):
    __slots__ = ("history",)
    HISTORY_FIELD_NUMBER: _ClassVar[int]
    history: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.MessageContainer]
    def __init__(self, history: _Optional[_Iterable[_Union[_messaging_pb2.MessageContainer, _Mapping]]] = ...) -> None: ...

class LoadDialogs(_message.Message):
    __slots__ = ("groups", "users", "dialogs", "user_peers", "group_peers")
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    USERS_FIELD_NUMBER: _ClassVar[int]
    DIALOGS_FIELD_NUMBER: _ClassVar[int]
    USER_PEERS_FIELD_NUMBER: _ClassVar[int]
    GROUP_PEERS_FIELD_NUMBER: _ClassVar[int]
    groups: _containers.RepeatedCompositeFieldContainer[_groups_pb2.Group]
    users: _containers.RepeatedCompositeFieldContainer[_users_pb2.User]
    dialogs: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.Dialog]
    user_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.UserOutPeer]
    group_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.GroupOutPeer]
    def __init__(self, groups: _Optional[_Iterable[_Union[_groups_pb2.Group, _Mapping]]] = ..., users: _Optional[_Iterable[_Union[_users_pb2.User, _Mapping]]] = ..., dialogs: _Optional[_Iterable[_Union[_messaging_pb2.Dialog, _Mapping]]] = ..., user_peers: _Optional[_Iterable[_Union[_peers_pb2.UserOutPeer, _Mapping]]] = ..., group_peers: _Optional[_Iterable[_Union[_peers_pb2.GroupOutPeer, _Mapping]]] = ...) -> None: ...

class LoadPinnedMessages(_message.Message):
    __slots__ = ("pinned_messages",)
    PINNED_MESSAGES_FIELD_NUMBER: _ClassVar[int]
    pinned_messages: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.MessageContainer]
    def __init__(self, pinned_messages: _Optional[_Iterable[_Union[_messaging_pb2.MessageContainer, _Mapping]]] = ...) -> None: ...

class LoadPeers(_message.Message):
    __slots__ = ("peers",)
    PEERS_FIELD_NUMBER: _ClassVar[int]
    peers: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.PeerInfo]
    def __init__(self, peers: _Optional[_Iterable[_Union[_messaging_pb2.PeerInfo, _Mapping]]] = ...) -> None: ...

class LoadPeerDialogs(_message.Message):
    __slots__ = ("dialogs", "groups", "users", "user_peers", "group_peers")
    DIALOGS_FIELD_NUMBER: _ClassVar[int]
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    USERS_FIELD_NUMBER: _ClassVar[int]
    USER_PEERS_FIELD_NUMBER: _ClassVar[int]
    GROUP_PEERS_FIELD_NUMBER: _ClassVar[int]
    dialogs: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.Dialog]
    groups: _containers.RepeatedCompositeFieldContainer[_groups_pb2.Group]
    users: _containers.RepeatedCompositeFieldContainer[_users_pb2.User]
    user_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.UserOutPeer]
    group_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.GroupOutPeer]
    def __init__(self, dialogs: _Optional[_Iterable[_Union[_messaging_pb2.Dialog, _Mapping]]] = ..., groups: _Optional[_Iterable[_Union[_groups_pb2.Group, _Mapping]]] = ..., users: _Optional[_Iterable[_Union[_users_pb2.User, _Mapping]]] = ..., user_peers: _Optional[_Iterable[_Union[_peers_pb2.UserOutPeer, _Mapping]]] = ..., group_peers: _Optional[_Iterable[_Union[_peers_pb2.GroupOutPeer, _Mapping]]] = ...) -> None: ...

class CreateTopic(_message.Message):
    __slots__ = ("topic_id",)
    TOPIC_ID_FIELD_NUMBER: _ClassVar[int]
    topic_id: _messaging_pb2.MessageId
    def __init__(self, topic_id: _Optional[_Union[_messaging_pb2.MessageId, _Mapping]] = ...) -> None: ...

class GetTopics(_message.Message):
    __slots__ = ("topics",)
    TOPICS_FIELD_NUMBER: _ClassVar[int]
    topics: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.Topic]
    def __init__(self, topics: _Optional[_Iterable[_Union[_messaging_pb2.Topic, _Mapping]]] = ...) -> None: ...

class PinTopics(_message.Message):
    __slots__ = ("topic_ids",)
    TOPIC_IDS_FIELD_NUMBER: _ClassVar[int]
    topic_ids: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.MessageId]
    def __init__(self, topic_ids: _Optional[_Iterable[_Union[_messaging_pb2.MessageId, _Mapping]]] = ...) -> None: ...

class GetTopicByID(_message.Message):
    __slots__ = ("topic",)
    TOPIC_FIELD_NUMBER: _ClassVar[int]
    topic: _messaging_pb2.Topic
    def __init__(self, topic: _Optional[_Union[_messaging_pb2.Topic, _Mapping]] = ...) -> None: ...

class ReorderPinnedTopics(_message.Message):
    __slots__ = ("topic_ids",)
    TOPIC_IDS_FIELD_NUMBER: _ClassVar[int]
    topic_ids: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.MessageId]
    def __init__(self, topic_ids: _Optional[_Iterable[_Union[_messaging_pb2.MessageId, _Mapping]]] = ...) -> None: ...

class PinDialogs(_message.Message):
    __slots__ = ("dialogs", "peers")
    DIALOGS_FIELD_NUMBER: _ClassVar[int]
    PEERS_FIELD_NUMBER: _ClassVar[int]
    dialogs: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.Dialog]
    peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.ExPeer]
    def __init__(self, dialogs: _Optional[_Iterable[_Union[_messaging_pb2.Dialog, _Mapping]]] = ..., peers: _Optional[_Iterable[_Union[_peers_pb2.ExPeer, _Mapping]]] = ...) -> None: ...

class LoadPinnedDialogs(_message.Message):
    __slots__ = ("dialogs",)
    DIALOGS_FIELD_NUMBER: _ClassVar[int]
    dialogs: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.Dialog]
    def __init__(self, dialogs: _Optional[_Iterable[_Union[_messaging_pb2.Dialog, _Mapping]]] = ...) -> None: ...

class LoadGroupedDialogs(_message.Message):
    __slots__ = ("dialogs", "users", "groups", "show_archived", "show_invite", "user_peers", "group_peers")
    DIALOGS_FIELD_NUMBER: _ClassVar[int]
    USERS_FIELD_NUMBER: _ClassVar[int]
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    SHOW_ARCHIVED_FIELD_NUMBER: _ClassVar[int]
    SHOW_INVITE_FIELD_NUMBER: _ClassVar[int]
    USER_PEERS_FIELD_NUMBER: _ClassVar[int]
    GROUP_PEERS_FIELD_NUMBER: _ClassVar[int]
    dialogs: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.DialogGroup]
    users: _containers.RepeatedCompositeFieldContainer[_users_pb2.User]
    groups: _containers.RepeatedCompositeFieldContainer[_groups_pb2.Group]
    show_archived: _collections_pb2.BoolValue
    show_invite: _collections_pb2.BoolValue
    user_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.UserOutPeer]
    group_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.GroupOutPeer]
    def __init__(self, dialogs: _Optional[_Iterable[_Union[_messaging_pb2.DialogGroup, _Mapping]]] = ..., users: _Optional[_Iterable[_Union[_users_pb2.User, _Mapping]]] = ..., groups: _Optional[_Iterable[_Union[_groups_pb2.Group, _Mapping]]] = ..., show_archived: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., show_invite: _Optional[_Union[_collections_pb2.BoolValue, _Mapping]] = ..., user_peers: _Optional[_Iterable[_Union[_peers_pb2.UserOutPeer, _Mapping]]] = ..., group_peers: _Optional[_Iterable[_Union[_peers_pb2.GroupOutPeer, _Mapping]]] = ...) -> None: ...

class ReorderPinnedDialogs(_message.Message):
    __slots__ = ("dialogs", "peers")
    DIALOGS_FIELD_NUMBER: _ClassVar[int]
    PEERS_FIELD_NUMBER: _ClassVar[int]
    dialogs: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.Dialog]
    peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.ExPeer]
    def __init__(self, dialogs: _Optional[_Iterable[_Union[_messaging_pb2.Dialog, _Mapping]]] = ..., peers: _Optional[_Iterable[_Union[_peers_pb2.ExPeer, _Mapping]]] = ...) -> None: ...

class LoadArchived(_message.Message):
    __slots__ = ("groups", "users", "dialogs", "next_offset", "user_peers", "group_peers")
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    USERS_FIELD_NUMBER: _ClassVar[int]
    DIALOGS_FIELD_NUMBER: _ClassVar[int]
    NEXT_OFFSET_FIELD_NUMBER: _ClassVar[int]
    USER_PEERS_FIELD_NUMBER: _ClassVar[int]
    GROUP_PEERS_FIELD_NUMBER: _ClassVar[int]
    groups: _containers.RepeatedCompositeFieldContainer[_groups_pb2.Group]
    users: _containers.RepeatedCompositeFieldContainer[_users_pb2.User]
    dialogs: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.Dialog]
    next_offset: _collections_pb2.BytesValue
    user_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.UserOutPeer]
    group_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.GroupOutPeer]
    def __init__(self, groups: _Optional[_Iterable[_Union[_groups_pb2.Group, _Mapping]]] = ..., users: _Optional[_Iterable[_Union[_users_pb2.User, _Mapping]]] = ..., dialogs: _Optional[_Iterable[_Union[_messaging_pb2.Dialog, _Mapping]]] = ..., next_offset: _Optional[_Union[_collections_pb2.BytesValue, _Mapping]] = ..., user_peers: _Optional[_Iterable[_Union[_peers_pb2.UserOutPeer, _Mapping]]] = ..., group_peers: _Optional[_Iterable[_Union[_peers_pb2.GroupOutPeer, _Mapping]]] = ...) -> None: ...

class LoadFolderDialogs(_message.Message):
    __slots__ = ("dialogs",)
    DIALOGS_FIELD_NUMBER: _ClassVar[int]
    dialogs: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.Dialog]
    def __init__(self, dialogs: _Optional[_Iterable[_Union[_messaging_pb2.Dialog, _Mapping]]] = ...) -> None: ...

class LoadFolders(_message.Message):
    __slots__ = ("folders", "unread_peers")
    FOLDERS_FIELD_NUMBER: _ClassVar[int]
    UNREAD_PEERS_FIELD_NUMBER: _ClassVar[int]
    folders: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.Folder]
    unread_peers: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.UnreadPeer]
    def __init__(self, folders: _Optional[_Iterable[_Union[_messaging_pb2.Folder, _Mapping]]] = ..., unread_peers: _Optional[_Iterable[_Union[_messaging_pb2.UnreadPeer, _Mapping]]] = ...) -> None: ...

class CreateFolder(_message.Message):
    __slots__ = ("folder_id", "index", "unread_peers")
    FOLDER_ID_FIELD_NUMBER: _ClassVar[int]
    INDEX_FIELD_NUMBER: _ClassVar[int]
    UNREAD_PEERS_FIELD_NUMBER: _ClassVar[int]
    folder_id: int
    index: int
    unread_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.ExPeer]
    def __init__(self, folder_id: _Optional[int] = ..., index: _Optional[int] = ..., unread_peers: _Optional[_Iterable[_Union[_peers_pb2.ExPeer, _Mapping]]] = ...) -> None: ...

class EditFolder(_message.Message):
    __slots__ = ("unread_peers",)
    UNREAD_PEERS_FIELD_NUMBER: _ClassVar[int]
    unread_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.ExPeer]
    def __init__(self, unread_peers: _Optional[_Iterable[_Union[_peers_pb2.ExPeer, _Mapping]]] = ...) -> None: ...

class ReorderFolders(_message.Message):
    __slots__ = ("folder_ids",)
    FOLDER_IDS_FIELD_NUMBER: _ClassVar[int]
    folder_ids: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, folder_ids: _Optional[_Iterable[int]] = ...) -> None: ...

class CreateReservedFolder(_message.Message):
    __slots__ = ("index", "unread_peers")
    INDEX_FIELD_NUMBER: _ClassVar[int]
    UNREAD_PEERS_FIELD_NUMBER: _ClassVar[int]
    index: int
    unread_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.ExPeer]
    def __init__(self, index: _Optional[int] = ..., unread_peers: _Optional[_Iterable[_Union[_peers_pb2.ExPeer, _Mapping]]] = ...) -> None: ...

class CreateThread(_message.Message):
    __slots__ = ("thread_id",)
    THREAD_ID_FIELD_NUMBER: _ClassVar[int]
    thread_id: int
    def __init__(self, thread_id: _Optional[int] = ...) -> None: ...

class GetMessagesRepliesInfo(_message.Message):
    __slots__ = ("containers",)
    CONTAINERS_FIELD_NUMBER: _ClassVar[int]
    containers: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.RepliesContainer]
    def __init__(self, containers: _Optional[_Iterable[_Union[_messaging_pb2.RepliesContainer, _Mapping]]] = ...) -> None: ...

class GetDiscussionMessage(_message.Message):
    __slots__ = ("discussion_message",)
    DISCUSSION_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    discussion_message: _messaging_pb2.MessageContainer
    def __init__(self, discussion_message: _Optional[_Union[_messaging_pb2.MessageContainer, _Mapping]] = ...) -> None: ...

class LoadReplies(_message.Message):
    __slots__ = ("history", "users", "user_peers")
    HISTORY_FIELD_NUMBER: _ClassVar[int]
    USERS_FIELD_NUMBER: _ClassVar[int]
    USER_PEERS_FIELD_NUMBER: _ClassVar[int]
    history: _containers.RepeatedCompositeFieldContainer[_messaging_pb2.MessageContainer]
    users: _containers.RepeatedCompositeFieldContainer[_users_pb2.User]
    user_peers: _containers.RepeatedCompositeFieldContainer[_peers_pb2.UserOutPeer]
    def __init__(self, history: _Optional[_Iterable[_Union[_messaging_pb2.MessageContainer, _Mapping]]] = ..., users: _Optional[_Iterable[_Union[_users_pb2.User, _Mapping]]] = ..., user_peers: _Optional[_Iterable[_Union[_peers_pb2.UserOutPeer, _Mapping]]] = ...) -> None: ...

class FetchProtectedMessage(_message.Message):
    __slots__ = ("history",)
    HISTORY_FIELD_NUMBER: _ClassVar[int]
    history: _messaging_pb2.MessageContainer
    def __init__(self, history: _Optional[_Union[_messaging_pb2.MessageContainer, _Mapping]] = ...) -> None: ...
