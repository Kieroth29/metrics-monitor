# metrics-monitor

Agents stream host and container metrics to a central collector over gRPC, stored in SQLite. Built for personal knowledge to learn gRPC.

## How it works

- `Register` (unary): the agent identifies itself and receives its sampling interval.
- `PushMetrics` (client streaming): the agent sends CPU, memory, disk and container status over one long-lived call.
- If the connection drops, the agent registers again and resumes, using exponential backoff with jitter.
- Writes are idempotent, so storing the same batch twice has no effect.

## Running

Requires [uv](https://docs.astral.sh/uv/). Container status needs Docker, or Podman with its Docker-compatible socket.

```bash
uv sync
uv run collector
uv run agent   # in another terminal
```

After changing the contract in `protos/`, run `make proto`.
