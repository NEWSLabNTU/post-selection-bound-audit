import hashlib
import json
import os
import re
import shlex
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path


FLOW_BYTES = 256 * 1024**2
PEERS = ("10.2.15.142", "10.4.42.243", "10.4.42.241")
SENDER = 'set -euo pipefail; head -c "$1" /dev/zero | tee >(wc -c | sed "s/^/SENDER_BYTES /" >&2)'
RECEIVER = 'set -euo pipefail; tee >(wc -c | sed "s/^/RECEIVER_BYTES /" >&2) | sha256sum'


def record(event, **fields):
    print(json.dumps({"event": event, "time": datetime.now().astimezone().isoformat(), **fields}), flush=True)


def ssh_arguments(peer):
    pin = Path.home() / "cl776_survey" / "cl776_route_known_hosts"
    return [
        "ssh", "-F", "none", "-T", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes",
        "-o", f"UserKnownHostsFile={pin}", "-o", "GlobalKnownHostsFile=none",
        "-o", "HostKeyAlgorithms=ssh-ed25519", "-o", "UpdateHostKeys=no", "-o", "ForwardAgent=no",
        "-o", "ClearAllForwardings=yes", "-o", "Compression=no", "-o", "ConnectTimeout=8",
        "-o", "ServerAliveInterval=5", "-o", "ServerAliveCountMax=2", f"thsxw@{peer}",
    ]


def probe(peer):
    for attempt in (1, 2):
        result = subprocess.run([*ssh_arguments(peer), "true"], capture_output=True, text=True, timeout=20)
        record("connect", peer=peer, attempt=attempt, status=result.returncode, stderr=result.stderr)
        if result.returncode == 0:
            return True
    return False


def stat(peer=None):
    if peer:
        command = "awk '$1 == \"cpu\" {print; exit}' /proc/stat"
        result = subprocess.run([*ssh_arguments(peer), command], check=True, capture_output=True, text=True, timeout=20)
        line = result.stdout.splitlines()[0]
    else:
        with open("/proc/stat", encoding="ascii") as stream:
            line = stream.readline()
    return [int(field) for field in line.split()[1:9]]


def busy(before, after):
    delta = [end - start for start, end in zip(before, after)]
    total = sum(delta)
    return 100 * (total - delta[3] - delta[4]) / total


def timed_endpoint(role, endpoint):
    code = SENDER if role == "sender" else RECEIVER
    return shlex.join([
        "/usr/bin/time", "-f", f"FLOW_CPU {role} {endpoint} %U %S %e", "bash", "-c", code,
        "cl776", str(FLOW_BYTES),
    ])


def flow(peer, direction):
    if direction == "118_to_peer":
        local = timed_endpoint("sender", "118")
        remote = timed_endpoint("receiver", "peer")
        pipeline = local + " | " + shlex.join([*ssh_arguments(peer), remote])
    else:
        remote = timed_endpoint("sender", "peer")
        local = timed_endpoint("receiver", "118")
        pipeline = shlex.join([*ssh_arguments(peer), remote]) + " | " + local
    return subprocess.run(
        ["timeout", "570", "bash", "-o", "pipefail", "-c", pipeline],
        capture_output=True, text=True,
    )


def reference_digest():
    chunk = bytes(1024**2)
    hasher = hashlib.sha256()
    for _ in range(FLOW_BYTES // len(chunk)):
        hasher.update(chunk)
    return hasher.hexdigest()


def batch(peer, direction, streams, expected_digest):
    peer_before = stat(peer)
    local_before = stat()
    clock = time.monotonic()
    with ThreadPoolExecutor(max_workers=streams) as pool:
        results = list(pool.map(lambda _: flow(peer, direction), range(streams)))
    seconds = time.monotonic() - clock
    local_after = stat()
    peer_after = stat(peer)
    for index, result in enumerate(results, 1):
        digest = re.findall(r"^([a-f0-9]{64})  -$", result.stdout, re.MULTILINE)
        counts = {
            role.lower(): [int(n) for n in re.findall(rf"^{role}_BYTES\s+(\d+)$", result.stderr, re.MULTILINE)]
            for role in ("SENDER", "RECEIVER")
        }
        valid = result.returncode == 0 and digest == [expected_digest] and all(count == [FLOW_BYTES] for count in counts.values())
        record("flow", peer=peer, direction=direction, streams=streams, index=index,
               status=result.returncode, bytes_expected=FLOW_BYTES, byte_counts=counts,
               digest_expected=expected_digest, stdout=result.stdout, stderr=result.stderr, valid=valid)
        if not valid:
            raise RuntimeError(f"Invalid {peer} {direction} flow #{index}")
    record("batch", peer=peer, direction=direction, streams=streams, seconds=seconds,
           verified_bytes=FLOW_BYTES * streams, mb_per_second=FLOW_BYTES * streams / seconds / 1e6,
           local_cpu_busy_pct=busy(local_before, local_after), peer_cpu_busy_pct=busy(peer_before, peer_after),
           local_cpu_before=local_before, local_cpu_after=local_after,
           peer_cpu_before=peer_before, peer_cpu_after=peer_after)


def main():
    if not os.environ.get("SSH_AUTH_SOCK"):
        raise RuntimeError("No session-bound forwarded agent on 118")
    reference = reference_digest()
    record("reference", planned_bytes=FLOW_BYTES, digest=reference)
    for peer in PEERS:
        if probe(peer):
            for direction in ("118_to_peer", "peer_to_118"):
                for streams in (1, 4):
                    batch(peer, direction, streams, reference)
    record("finished")


if __name__ == "__main__":
    main()
