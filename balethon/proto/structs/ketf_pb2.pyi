from ..structs import collections_pb2 as _collections_pb2
from ..structs import files_pb2 as _files_pb2
from .. import enums_pb2 as _enums_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class InlineCallbackAnswer(_message.Message):
    __slots__ = ("text", "type")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    text: str
    type: _enums_pb2.InlineCallbackAnswerType
    def __init__(self, text: _Optional[str] = ..., type: _Optional[_Union[_enums_pb2.InlineCallbackAnswerType, str]] = ...) -> None: ...

class InlineMode(_message.Message):
    __slots__ = ("enabled", "placeholder")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    PLACEHOLDER_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    placeholder: _collections_pb2.StringValue
    def __init__(self, enabled: bool = ..., placeholder: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ...) -> None: ...

class WebApp(_message.Message):
    __slots__ = ("url", "short_name", "title", "description", "image")
    URL_FIELD_NUMBER: _ClassVar[int]
    SHORT_NAME_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    url: str
    short_name: str
    title: str
    description: str
    image: _files_pb2.ImageLocation
    def __init__(self, url: _Optional[str] = ..., short_name: _Optional[str] = ..., title: _Optional[str] = ..., description: _Optional[str] = ..., image: _Optional[_Union[_files_pb2.ImageLocation, _Mapping]] = ...) -> None: ...

class BotInfo(_message.Message):
    __slots__ = ("web_app", "inline_mode")
    WEB_APP_FIELD_NUMBER: _ClassVar[int]
    INLINE_MODE_FIELD_NUMBER: _ClassVar[int]
    web_app: _containers.RepeatedCompositeFieldContainer[WebApp]
    inline_mode: InlineMode
    def __init__(self, web_app: _Optional[_Iterable[_Union[WebApp, _Mapping]]] = ..., inline_mode: _Optional[_Union[InlineMode, _Mapping]] = ...) -> None: ...
