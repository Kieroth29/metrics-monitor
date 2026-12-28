import sqlite3

from metrics_monitor import collector_pb2 as pb

SCHEMA = """
CREATE TABLE IF NOT EXISTS agents (
    agent_id TEXT PRIMARY KEY,
    label TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS host_samples (
    agent_id TEXT NOT NULL REFERENCES agents,
    collected_at INTEGER NOT NULL,
    cpu_percent REAL NOT NULL,
    memory_used_bytes INTEGER NOT NULL,
    memory_total_bytes INTEGER NOT NULL,
    PRIMARY KEY (agent_id, collected_at)
);
CREATE TABLE IF NOT EXISTS disk_samples (
    agent_id TEXT NOT NULL REFERENCES agents,
    collected_at INTEGER NOT NULL,
    mountpoint TEXT NOT NULL,
    used_bytes INTEGER NOT NULL,
    total_bytes INTEGER NOT NULL,
    PRIMARY KEY (agent_id, collected_at, mountpoint)
);
CREATE TABLE IF NOT EXISTS container_samples (
    agent_id TEXT NOT NULL REFERENCES agents,
    collected_at INTEGER NOT NULL,
    name TEXT NOT NULL,
    image TEXT NOT NULL,
    state TEXT NOT NULL,
    restart_count INTEGER NOT NULL,
    PRIMARY KEY (agent_id, collected_at, name)
);
"""


def connect():
    db = sqlite3.connect("metrics.db")
    db.execute("PRAGMA journal_mode = WAL")
    db.execute("PRAGMA foreign_keys = ON")
    return db


def save_agent(db, agent_id, label):
    with db:
        db.execute(
            "INSERT INTO agents VALUES (?, ?) "
            "ON CONFLICT (agent_id) DO UPDATE SET label = excluded.label",
            (agent_id, label),
        )


def save_batch(db, batch):
    ts = batch.collected_at.ToMilliseconds()
    host = batch.host
    container_report = batch.container_report
    with db:
        db.execute(
            "INSERT OR IGNORE INTO host_samples VALUES (?, ?, ?, ?, ?)",
            (batch.agent_id, ts, host.cpu_percent,
             host.memory_used_bytes, host.memory_total_bytes),
        )
        db.executemany(
            "INSERT OR IGNORE INTO disk_samples VALUES (?, ?, ?, ?, ?)",
            [(batch.agent_id, ts, d.mountpoint, d.used_bytes, d.total_bytes)
             for d in host.disks],
        )

        if batch.HasField("container_report"):
            db.executemany(
                "INSERT OR IGNORE INTO container_samples VALUES (?, ?, ?, ?, ?, ?)",
                [(batch.agent_id, ts, c.name, c.image, pb.ContainerState.Name(c.state), c.restart_count)
                 for c in container_report.containers],
            )
