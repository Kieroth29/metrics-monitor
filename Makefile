.PHONY: proto
proto:
	uv run python -m grpc_tools.protoc -I protos --python_out=src --pyi_out=src --grpc_python_out=src protos/metrics_monitor/collector.proto
