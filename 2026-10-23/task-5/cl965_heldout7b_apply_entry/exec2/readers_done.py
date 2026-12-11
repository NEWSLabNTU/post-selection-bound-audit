"""Wrap the two database-reading stages and attest their completion for one exact list."""

import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


def run(list_path, receipt_path, commands):
    if receipt_path.exists():
        raise FileExistsError(receipt_path)
    source = list_path.read_bytes()
    ordered = ('enumerate_recordings', 'convert_scenarios')
    if set(commands) != set(ordered):
        raise ValueError('missing required database reader')
    ended = {}
    for reader in ordered:
        subprocess.run(commands[reader], check=True)
        ended[reader] = datetime.now(timezone.utc).isoformat(timespec='seconds')
    if list_path.read_bytes() != source:
        raise ValueError('extraction list changed while database readers were active')
    receipt = {'schema': 'cl965-db-readers-done-v1', 'list_sha256': hashlib.sha256(source).hexdigest(),
               'reader_end_utc': ended}
    with receipt_path.open('x', encoding='utf-8') as handle:
        json.dump(receipt, handle, sort_keys=True)


if __name__ == '__main__':
    paths, receipt, command_file = map(Path, sys.argv[1:])
    run(paths, receipt, json.loads(command_file.read_bytes()))
