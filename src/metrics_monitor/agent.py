import grpc
import random
import socket
import time
import uuid

from pathlib import Path

import psutil

from metrics_monitor import collector_pb2 as pb
from metrics_monitor import collector_pb2_grpc as pb_grpc

from metrics_monitor.metrics import build_batch

ID_FILE = Path.home() / ".local/state/metrics-monitor/agent_id"
RETRYABLE = {grpc.StatusCode.UNAVAILABLE, grpc.StatusCode.DEADLINE_EXCEEDED}
MAX_DELAY = 30


def load_agent_id():
    if ID_FILE.exists():
        return ID_FILE.read_text().strip()
    agent_id = str(uuid.uuid4())
    ID_FILE.parent.mkdir(parents=True, exist_ok=True)
    ID_FILE.write_text(agent_id)
    return agent_id


def run(stub, agent_id):
    request = pb.RegisterRequest(agent_id=agent_id, label=socket.gethostname())
    attempt = 0
    while True:
        try:
            config = stub.Register(request, timeout=3)
            attempt = 0
            print("connected")
            stub.PushMetrics(batches(agent_id, config.sample_interval_seconds))
        except grpc.RpcError as e:
            if e.code() not in RETRYABLE:
                raise
            delay = random.uniform(0, min(MAX_DELAY, 2**attempt))
            print(f"{e.code().name}, retrying in {delay:.1f}s")
            time.sleep(delay)
            attempt = min(attempt + 1, 10)


def batches(agent_id, interval):
    psutil.cpu_percent()
    while True:
        time.sleep(interval)
        yield build_batch(agent_id)


def main():
    agent_id = load_agent_id()
    with grpc.insecure_channel("127.0.0.1:50051") as channel:
        stub = pb_grpc.CollectorStub(channel)
        try:
            run(stub, agent_id)
        except KeyboardInterrupt:
            pass

if __name__ == "__main__":
    main()
