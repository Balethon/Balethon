from ..structs import peers_pb2 as _peers_pb2
from ..structs import files_pb2 as _files_pb2
from ..structs import collections_pb2 as _collections_pb2
from .. import enums_pb2 as _enums_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class GetNasimFileUploadUrl(_message.Message):
    __slots__ = ("expected_size", "crc", "uid", "name", "mime_type", "ex_peer", "send_type", "chunk_size", "compressed_size", "file_kind", "temporary_lifetime_days")
    EXPECTED_SIZE_FIELD_NUMBER: _ClassVar[int]
    CRC_FIELD_NUMBER: _ClassVar[int]
    UID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    MIME_TYPE_FIELD_NUMBER: _ClassVar[int]
    EX_PEER_FIELD_NUMBER: _ClassVar[int]
    SEND_TYPE_FIELD_NUMBER: _ClassVar[int]
    CHUNK_SIZE_FIELD_NUMBER: _ClassVar[int]
    COMPRESSED_SIZE_FIELD_NUMBER: _ClassVar[int]
    FILE_KIND_FIELD_NUMBER: _ClassVar[int]
    TEMPORARY_LIFETIME_DAYS_FIELD_NUMBER: _ClassVar[int]
    expected_size: int
    crc: int
    uid: int
    name: str
    mime_type: str
    ex_peer: _peers_pb2.ExPeer
    send_type: _files_pb2.SendTypeValue
    chunk_size: int
    compressed_size: int
    file_kind: _enums_pb2.FileKind
    temporary_lifetime_days: int
    def __init__(self, expected_size: _Optional[int] = ..., crc: _Optional[int] = ..., uid: _Optional[int] = ..., name: _Optional[str] = ..., mime_type: _Optional[str] = ..., ex_peer: _Optional[_Union[_peers_pb2.ExPeer, _Mapping]] = ..., send_type: _Optional[_Union[_files_pb2.SendTypeValue, _Mapping]] = ..., chunk_size: _Optional[int] = ..., compressed_size: _Optional[int] = ..., file_kind: _Optional[_Union[_enums_pb2.FileKind, str]] = ..., temporary_lifetime_days: _Optional[int] = ...) -> None: ...

class GetNasimFileUploadResume(_message.Message):
    __slots__ = ("file",)
    FILE_FIELD_NUMBER: _ClassVar[int]
    file: _files_pb2.FileLocation
    def __init__(self, file: _Optional[_Union[_files_pb2.FileLocation, _Mapping]] = ...) -> None: ...

class FileUploadCancel(_message.Message):
    __slots__ = ("file",)
    FILE_FIELD_NUMBER: _ClassVar[int]
    file: _files_pb2.FileLocation
    def __init__(self, file: _Optional[_Union[_files_pb2.FileLocation, _Mapping]] = ...) -> None: ...

class GetUploadLimits(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetNasimFileUrl(_message.Message):
    __slots__ = ("file",)
    FILE_FIELD_NUMBER: _ClassVar[int]
    file: _files_pb2.FileLocation
    def __init__(self, file: _Optional[_Union[_files_pb2.FileLocation, _Mapping]] = ...) -> None: ...

class GetNasimFileUrls(_message.Message):
    __slots__ = ("files", "ciphertext")
    FILES_FIELD_NUMBER: _ClassVar[int]
    CIPHERTEXT_FIELD_NUMBER: _ClassVar[int]
    files: _containers.RepeatedCompositeFieldContainer[_files_pb2.FileLocation]
    ciphertext: bool
    def __init__(self, files: _Optional[_Iterable[_Union[_files_pb2.FileLocation, _Mapping]]] = ..., ciphertext: bool = ...) -> None: ...

class GetNasimFilePublicUrl(_message.Message):
    __slots__ = ("peer", "file", "filename")
    PEER_FIELD_NUMBER: _ClassVar[int]
    FILE_FIELD_NUMBER: _ClassVar[int]
    FILENAME_FIELD_NUMBER: _ClassVar[int]
    peer: _peers_pb2.Peer
    file: _files_pb2.FileLocation
    filename: _collections_pb2.StringValue
    def __init__(self, peer: _Optional[_Union[_peers_pb2.Peer, _Mapping]] = ..., file: _Optional[_Union[_files_pb2.FileLocation, _Mapping]] = ..., filename: _Optional[_Union[_collections_pb2.StringValue, _Mapping]] = ...) -> None: ...

class GetFileHashes(_message.Message):
    __slots__ = ("file", "offset")
    FILE_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    file: _files_pb2.FileLocation
    offset: int
    def __init__(self, file: _Optional[_Union[_files_pb2.FileLocation, _Mapping]] = ..., offset: _Optional[int] = ...) -> None: ...
