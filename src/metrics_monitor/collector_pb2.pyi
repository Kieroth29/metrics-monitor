import datetime

from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ContainerState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CONTAINER_STATE_UNSPECIFIED: _ClassVar[ContainerState]
    CONTAINER_STATE_RUNNING: _ClassVar[ContainerState]
    CONTAINER_STATE_EXITED: _ClassVar[ContainerState]
    CONTAINER_STATE_PAUSED: _ClassVar[ContainerState]
    CONTAINER_STATE_RESTARTING: _ClassVar[ContainerState]
CONTAINER_STATE_UNSPECIFIED: ContainerState
CONTAINER_STATE_RUNNING: ContainerState
CONTAINER_STATE_EXITED: ContainerState
CONTAINER_STATE_PAUSED: ContainerState
CONTAINER_STATE_RESTARTING: ContainerState

class RegisterRequest(_message.Message):
    __slots__ = ("agent_id", "label")
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    agent_id: str
    label: str
    def __init__(self, agent_id: _Optional[str] = ..., label: _Optional[str] = ...) -> None: ...

class RegisterResponse(_message.Message):
    __slots__ = ("sample_interval_seconds",)
    SAMPLE_INTERVAL_SECONDS_FIELD_NUMBER: _ClassVar[int]
    sample_interval_seconds: int
    def __init__(self, sample_interval_seconds: _Optional[int] = ...) -> None: ...

class MetricsBatch(_message.Message):
    __slots__ = ("agent_id", "collected_at", "host", "container_report")
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    COLLECTED_AT_FIELD_NUMBER: _ClassVar[int]
    HOST_FIELD_NUMBER: _ClassVar[int]
    CONTAINER_REPORT_FIELD_NUMBER: _ClassVar[int]
    agent_id: str
    collected_at: _timestamp_pb2.Timestamp
    host: HostMetrics
    container_report: ContainerReport
    def __init__(self, agent_id: _Optional[str] = ..., collected_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., host: _Optional[_Union[HostMetrics, _Mapping]] = ..., container_report: _Optional[_Union[ContainerReport, _Mapping]] = ...) -> None: ...

class HostMetrics(_message.Message):
    __slots__ = ("cpu_percent", "memory_used_bytes", "memory_total_bytes", "disks")
    CPU_PERCENT_FIELD_NUMBER: _ClassVar[int]
    MEMORY_USED_BYTES_FIELD_NUMBER: _ClassVar[int]
    MEMORY_TOTAL_BYTES_FIELD_NUMBER: _ClassVar[int]
    DISKS_FIELD_NUMBER: _ClassVar[int]
    cpu_percent: float
    memory_used_bytes: int
    memory_total_bytes: int
    disks: _containers.RepeatedCompositeFieldContainer[DiskUsage]
    def __init__(self, cpu_percent: _Optional[float] = ..., memory_used_bytes: _Optional[int] = ..., memory_total_bytes: _Optional[int] = ..., disks: _Optional[_Iterable[_Union[DiskUsage, _Mapping]]] = ...) -> None: ...

class DiskUsage(_message.Message):
    __slots__ = ("mountpoint", "used_bytes", "total_bytes")
    MOUNTPOINT_FIELD_NUMBER: _ClassVar[int]
    USED_BYTES_FIELD_NUMBER: _ClassVar[int]
    TOTAL_BYTES_FIELD_NUMBER: _ClassVar[int]
    mountpoint: str
    used_bytes: int
    total_bytes: int
    def __init__(self, mountpoint: _Optional[str] = ..., used_bytes: _Optional[int] = ..., total_bytes: _Optional[int] = ...) -> None: ...

class PushSummary(_message.Message):
    __slots__ = ("batches_received",)
    BATCHES_RECEIVED_FIELD_NUMBER: _ClassVar[int]
    batches_received: int
    def __init__(self, batches_received: _Optional[int] = ...) -> None: ...

class ContainerReport(_message.Message):
    __slots__ = ("containers",)
    CONTAINERS_FIELD_NUMBER: _ClassVar[int]
    containers: _containers.RepeatedCompositeFieldContainer[ContainerStatus]
    def __init__(self, containers: _Optional[_Iterable[_Union[ContainerStatus, _Mapping]]] = ...) -> None: ...

class ContainerStatus(_message.Message):
    __slots__ = ("name", "image", "state", "restart_count")
    NAME_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    RESTART_COUNT_FIELD_NUMBER: _ClassVar[int]
    name: str
    image: str
    state: ContainerState
    restart_count: int
    def __init__(self, name: _Optional[str] = ..., image: _Optional[str] = ..., state: _Optional[_Union[ContainerState, str]] = ..., restart_count: _Optional[int] = ...) -> None: ...
