from .. import enums_pb2 as _enums_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class OpenGraphImage(_message.Message):
    __slots__ = ("url", "secure_url", "type", "height", "width")
    URL_FIELD_NUMBER: _ClassVar[int]
    SECURE_URL_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    url: str
    secure_url: str
    type: str
    height: int
    width: int
    def __init__(self, url: _Optional[str] = ..., secure_url: _Optional[str] = ..., type: _Optional[str] = ..., height: _Optional[int] = ..., width: _Optional[int] = ...) -> None: ...

class OpenGraphObject(_message.Message):
    __slots__ = ("type", "url", "title", "description", "images")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    IMAGES_FIELD_NUMBER: _ClassVar[int]
    type: str
    url: str
    title: str
    description: str
    images: _containers.RepeatedCompositeFieldContainer[OpenGraphImage]
    def __init__(self, type: _Optional[str] = ..., url: _Optional[str] = ..., title: _Optional[str] = ..., description: _Optional[str] = ..., images: _Optional[_Iterable[_Union[OpenGraphImage, _Mapping]]] = ...) -> None: ...

class LinkPreview(_message.Message):
    __slots__ = ("link_preview_type", "open_graph_object")
    LINK_PREVIEW_TYPE_FIELD_NUMBER: _ClassVar[int]
    OPEN_GRAPH_OBJECT_FIELD_NUMBER: _ClassVar[int]
    link_preview_type: _enums_pb2.LinkPreviewType
    open_graph_object: OpenGraphObject
    def __init__(self, link_preview_type: _Optional[_Union[_enums_pb2.LinkPreviewType, str]] = ..., open_graph_object: _Optional[_Union[OpenGraphObject, _Mapping]] = ...) -> None: ...
