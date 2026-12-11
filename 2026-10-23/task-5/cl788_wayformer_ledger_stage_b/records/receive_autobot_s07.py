"""Verify the exact 241 SSH receipt and save its AutoBot anchor archive."""

import argparse
import base64
from hashlib import sha256
import json
from pathlib import Path


TASK = Path(__file__).resolve().parents[1]
LOGS = TASK.parent / 'cl131_post_seed2_tools/phase_b/ssh_log'


def digest(raw):
    return sha256(raw).hexdigest()


def check(label, actual, expected):
    print(f'{label}: observed={actual!r} expected={expected!r}', flush=True)
    if actual != expected:
        raise ValueError(label)


def payload(stdout):
    lines = stdout.splitlines()
    encoded, = [line.split(b' ', 1)[1] for line in lines if line.startswith(b'S07_PAYLOAD ')]
    terminal, = [line.split(b' ', 1)[1] for line in lines if line.startswith(b'S07_REMOTE_DONE ')]
    return base64.b64decode(encoded, validate=True), json.loads(terminal)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('number', type=int)
    parser.add_argument('request', type=Path)
    parser.add_argument('destination', type=Path)
    args = parser.parse_args()
    destination = args.destination.resolve()
    check('input receipt is written within this task', destination.parent, TASK / 'records')
    if destination.exists():
        raise FileExistsError(destination)
    log = LOGS / f'{args.number:04d}_10.4.42.241'
    meta = json.loads((log / 'meta.json').read_bytes())
    raw = (log / 'stdout.txt').read_bytes()
    errors = (log / 'stderr.txt').read_bytes()
    check('wrapper host and process exit', (meta['n'], meta['host'], meta['rc']), (args.number, '10.4.42.241', 0))
    check('exact submitted script SHA', meta['request_sha256'], digest(args.request.read_bytes()))
    check('wrapper stdout SHA', digest(raw), meta['stdout_sha256'])
    check('wrapper stderr SHA', digest(errors), meta['stderr_sha256'])
    identity, = [json.loads(line.split(b' ', 1)[1]) for line in errors.splitlines()
                 if line.startswith(b'S07_SOURCE_IDENTITY ')]
    archive, receipt = payload(raw)
    check('remote terminal', (receipt['host'], receipt['archive']), (241, 'autobot_anchor_history.tar.gz'))
    check('archive byte count and SHA', (len(archive), digest(archive)), (receipt['bytes'], receipt['sha256']))
    destination.mkdir()
    (destination / receipt['archive']).write_bytes(archive)
    receipt.update(ssh_number=meta['n'], ssh_request_sha256=meta['request_sha256'], ssh_stdout_sha256=meta['stdout_sha256'],
                   ssh_stderr_sha256=meta['stderr_sha256'], source_identity=identity)
    path = destination / 'AUTOBOT_INPUT_RECEIPT.json'
    path.write_text(json.dumps(receipt, indent=2, sort_keys=True) + '\n', encoding='utf-8')
    print('S07_INPUT_ACCEPTED', json.dumps(receipt, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
