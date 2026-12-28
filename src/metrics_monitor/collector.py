from concurrent import futures
from contextlib import closing

import grpc

from metrics_monitor import collector_pb2 as pb
from metrics_monitor import collector_pb2_grpc as pb_grpc
from metrics_monitor import storage


class CollectorService(pb_grpc.CollectorServicer):
    def Register(self, request, context):
        if not request.agent_id:
            context.abort(grpc.StatusCode.INVALID_ARGUMENT,
                          "agent_id is required")
        print(f"registered {request.label} ({request.agent_id})")

        with closing(storage.connect()) as db:
            storage.save_agent(db, request.agent_id, request.label)

        return pb.RegisterResponse(sample_interval_seconds=2)

    def PushMetrics(self, request_iterator, context):
        received = 0
        with closing(storage.connect()) as db:
            for batch in request_iterator:
                storage.save_batch(db, batch)
                received += 1
        return pb.PushSummary(batches_received=received)


def main():
    with closing(storage.connect()) as db:
        db.executescript(storage.SCHEMA)

    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    pb_grpc.add_CollectorServicer_to_server(CollectorService(), server)
    server.add_insecure_port("127.0.0.1:50051")
    server.start()

    try:
        server.wait_for_termination()
    except KeyboardInterrupt:
        server.stop(grace=5).wait()


if __name__ == "__main__":
    main()
