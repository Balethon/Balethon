from ..structs import files_pb2 as _files_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class GetNasimFileUploadUrl(_message.Message):
    __slots__ = ("file_id", "url", "duplicate", "chunk_size", "block_size", "permanent", "temporary", "temporary_expires_at")
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    DUPLICATE_FIELD_NUMBER: _ClassVar[int]
    CHUNK_SIZE_FIELD_NUMBER: _ClassVar[int]
    BLOCK_SIZE_FIELD_NUMBER: _ClassVar[int]
    PERMANENT_FIELD_NUMBER: _ClassVar[int]
    TEMPORARY_FIELD_NUMBER: _ClassVar[int]
    TEMPORARY_EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    file_id: int
    url: str
    duplicate: bool
    chunk_size: int
    block_size: int
    permanent: _files_pb2.UploadAllowance
    temporary: _files_pb2.UploadAllowance
    temporary_expires_at: int
    def __init__(self, file_id: _Optional[int] = ..., url: _Optional[str] = ..., duplicate: bool = ..., chunk_size: _Optional[int] = ..., block_size: _Optional[int] = ..., permanent: _Optional[_Union[_files_pb2.UploadAllowance, _Mapping]] = ..., temporary: _Optional[_Union[_files_pb2.UploadAllowance, _Mapping]] = ..., temporary_expires_at: _Optional[int] = ...) -> None: ...

class GetNasimFileUploadResume(_message.Message):
    __slots__ = ("file_url", "can_resume")
    FILE_URL_FIELD_NUMBER: _ClassVar[int]
    CAN_RESUME_FIELD_NUMBER: _ClassVar[int]
    file_url: _files_pb2.FileUrlDescription
    can_resume: bool
    def __init__(self, file_url: _Optional[_Union[_files_pb2.FileUrlDescription, _Mapping]] = ..., can_resume: bool = ...) -> None: ...

class FileUploadCancel(_message.Message):
    __slots__ = ("canceled",)
    CANCELED_FIELD_NUMBER: _ClassVar[int]
    canceled: bool
    def __init__(self, canceled: bool = ...) -> None: ...

class GetUploadLimits(_message.Message):
    __slots__ = ("upload_limit_bytes", "temporary_max_bytes", "permanent_max_bytes", "bought_capacity_remaining_bytes", "bought_capacity_unlimited", "permanent", "temporary", "temporary_lifetime_days")
    UPLOAD_LIMIT_BYTES_FIELD_NUMBER: _ClassVar[int]
    TEMPORARY_MAX_BYTES_FIELD_NUMBER: _ClassVar[int]
    PERMANENT_MAX_BYTES_FIELD_NUMBER: _ClassVar[int]
    BOUGHT_CAPACITY_REMAINING_BYTES_FIELD_NUMBER: _ClassVar[int]
    BOUGHT_CAPACITY_UNLIMITED_FIELD_NUMBER: _ClassVar[int]
    PERMANENT_FIELD_NUMBER: _ClassVar[int]
    TEMPORARY_FIELD_NUMBER: _ClassVar[int]
    TEMPORARY_LIFETIME_DAYS_FIELD_NUMBER: _ClassVar[int]
    upload_limit_bytes: int
    temporary_max_bytes: int
    permanent_max_bytes: int
    bought_capacity_remaining_bytes: int
    bought_capacity_unlimited: bool
    permanent: _files_pb2.UploadAllowance
    temporary: _files_pb2.UploadAllowance
    temporary_lifetime_days: int
    def __init__(self, upload_limit_bytes: _Optional[int] = ..., temporary_max_bytes: _Optional[int] = ..., permanent_max_bytes: _Optional[int] = ..., bought_capacity_remaining_bytes: _Optional[int] = ..., bought_capacity_unlimited: bool = ..., permanent: _Optional[_Union[_files_pb2.UploadAllowance, _Mapping]] = ..., temporary: _Optional[_Union[_files_pb2.UploadAllowance, _Mapping]] = ..., temporary_lifetime_days: _Optional[int] = ...) -> None: ...

class GetNasimFileUrl(_message.Message):
    __slots__ = ("file_url",)
    FILE_URL_FIELD_NUMBER: _ClassVar[int]
    file_url: _files_pb2.FileUrlDescription
    def __init__(self, file_url: _Optional[_Union[_files_pb2.FileUrlDescription, _Mapping]] = ...) -> None: ...

class GetNasimFileUrls(_message.Message):
    __slots__ = ("file_urls",)
    FILE_URLS_FIELD_NUMBER: _ClassVar[int]
    file_urls: _containers.RepeatedCompositeFieldContainer[_files_pb2.FileUrlDescription]
    def __init__(self, file_urls: _Optional[_Iterable[_Union[_files_pb2.FileUrlDescription, _Mapping]]] = ...) -> None: ...

class GetNasimFilePublicUrl(_message.Message):
    __slots__ = ("file_url",)
    FILE_URL_FIELD_NUMBER: _ClassVar[int]
    file_url: _files_pb2.FileUrlDescription
    def __init__(self, file_url: _Optional[_Union[_files_pb2.FileUrlDescription, _Mapping]] = ...) -> None: ...

class GetFileHashes(_message.Message):
    __slots__ = ("chunk_size", "hashes")
    CHUNK_SIZE_FIELD_NUMBER: _ClassVar[int]
    HASHES_FIELD_NUMBER: _ClassVar[int]
    chunk_size: int
    hashes: _containers.RepeatedCompositeFieldContainer[_files_pb2.FileChunkHash]
    def __init__(self, chunk_size: _Optional[int] = ..., hashes: _Optional[_Iterable[_Union[_files_pb2.FileChunkHash, _Mapping]]] = ...) -> None: ...
