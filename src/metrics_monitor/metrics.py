import time

from contextlib import closing

import docker
import psutil
import requests

from metrics_monitor import collector_pb2 as pb

MOUNTPOINTS = ["/"]

STATES = {
    "running": pb.CONTAINER_STATE_RUNNING,
    "exited": pb.CONTAINER_STATE_EXITED,
    "paused": pb.CONTAINER_STATE_PAUSED,
    "restarting": pb.CONTAINER_STATE_RESTARTING,
}


def collect_host():
    memory = psutil.virtual_memory()
    disks = []
    for mountpoint in MOUNTPOINTS:
        usage = psutil.disk_usage(mountpoint)
        disks.append(
            pb.DiskUsage(mountpoint=mountpoint,
                         used_bytes=usage.used, total_bytes=usage.total)
        )
    return pb.HostMetrics(
        cpu_percent=psutil.cpu_percent(),
        memory_used_bytes=memory.total - memory.available,
        memory_total_bytes=memory.total,
        disks=disks,
    )


def collect_containers():
    try:
        with closing(docker.from_env()) as client:
            containers = client.containers.list(all=True, ignore_removed=True)
    except (docker.errors.DockerException, requests.RequestException) as e:
        print(f"container runtime unavailable: {e}")
        return None
    return pb.ContainerReport(
        containers=[
            pb.ContainerStatus(
                name=c.name,
                image=c.attrs["Config"]["Image"],
                state=STATES.get(c.status, pb.CONTAINER_STATE_UNSPECIFIED),
                restart_count=c.attrs.get("RestartCount", 0),
            )
            for c in containers
        ]
    )


def build_batch(agent_id):
    batch = pb.MetricsBatch(
        agent_id=agent_id, host=collect_host(), container_report=collect_containers())
    batch.collected_at.GetCurrentTime()
    return batch


if __name__ == "__main__":
    psutil.cpu_percent()
    time.sleep(1)
    batch = build_batch("dev-1")
    print(batch)
    print(len(batch.SerializeToString()), "bytes")
