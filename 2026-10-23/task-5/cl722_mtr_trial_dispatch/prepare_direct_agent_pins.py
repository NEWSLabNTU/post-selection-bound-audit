"""Build a task-local pair of already-pinned public host keys for agent constraints."""
import subprocess
from pathlib import Path

import direct_probe_r2 as probe


def main():
    wire = probe.relay.wire
    wire.verify_source_pin()
    wire.verify_binding(probe.PIN, probe.PIN_SHA)
    remote = subprocess.run(['ssh-keygen', '-F', '10.4.42.243', '-f', str(wire.PIN_STORE_243)],
                            capture_output=True, check=True, timeout=10)
    keys = [line for line in remote.stdout.splitlines() if len(line.split()) >= 3
            and line.split()[1] == b'ssh-ed25519' and not line.startswith(b'#')]
    if len(keys) != 1:
        raise ValueError('expected one previously pinned 243 ED25519 public host key')
    payload = keys[0] + b'\n' + probe.PIN.read_bytes().rstrip() + b'\n'
    path = Path(__file__).resolve().parent / 'direct_agent_constraints_20261128.known_hosts'
    with path.open('xb') as output:
        output.write(payload)
    print(f'TASK_HOST_PINS {path.name} sha256={wire.sha(payload)} count=2')


if __name__ == '__main__':
    main()
