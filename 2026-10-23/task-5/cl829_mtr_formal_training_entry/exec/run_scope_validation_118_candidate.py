"""Candidate client: prepare --render-only now; remote execution needs a later ruling.

The explicit execution flag is not an authorization by itself. The recovery
supplement permits local preparation only, so do not use it in this round.
"""

import argparse
import hashlib
import json
from pathlib import Path

from run_smoke_118 import HERE, INTERPRETER, load


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--render-only', action='store_true')
    parser.add_argument('--execute-after-separate-ruling', action='store_true')
    args = parser.parse_args()
    if args.render_only == args.execute_after_separate_ruling:
        raise ValueError('Select exactly one candidate client operation')
    directory = HERE / 'prepared_recovery_v1'
    manifest = json.loads((directory / 'manifest.json').read_bytes())
    for name, expected in manifest.items():
        if hashlib.sha256((directory / name).read_bytes()).hexdigest() != expected:
            raise ValueError('Prepared candidate binding differs')
    packet = json.loads((directory / 'packet.json').read_bytes())
    policy = json.loads((directory / 'policy.json').read_bytes())
    raw = (HERE / 'supervise_scope_validation_118.py').read_bytes()
    body = raw + ('\nrun(json.loads(' + repr(json.dumps(packet)) + '))\n').encode()
    command = ['/usr/bin/env', *[key + '=' + value for key, value in sorted(policy['environment'].items())],
               INTERPRETER, '-I', '-S', '-B', '-']
    if args.render_only:
        for name, data in [('candidate_remote_program.py', body),
                           ('candidate_command.json', (json.dumps(command, indent=2) + '\n').encode())]:
            with (directory / name).open('xb') as handle:
                handle.write(data)
            print('CANDIDATE_RENDER', name, hashlib.sha256(data).hexdigest())
        return
    if body != (directory / 'candidate_remote_program.py').read_bytes() or command != json.loads((directory / 'candidate_command.json').read_bytes()):
        raise ValueError('Executed target bytes differ from the rendered review artifact')
    record = HERE / 'records/scope_recovery_target_validation_v1'
    record.mkdir()
    client = load()
    client.RECORDS = record
    client.logged('118', ['nvidia-smi'], 'first_nvidia_smi.txt')
    client.logged('118', command, 'remote.txt', body,
                  ('candidate_remote_program.py', hashlib.sha256(body).hexdigest()), timeout=460)


if __name__ == '__main__':
    main()
