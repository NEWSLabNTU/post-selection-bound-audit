"""Summarize the saved CL829 WOMD v2 order-verification evidence."""

import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
RAW = HERE / 'records/womd_reference_confirmation/ssh_log/0001_10.4.42.241/stdout.txt'


def main():
    raw = RAW.read_bytes()
    rows = raw.decode().splitlines()

    def select(prefix):
        return [json.loads(line[len(prefix) + 1:]) for line in rows if line.startswith(prefix + ' ')]

    roots = select('AUTOBOT_LIST')
    configs = select('AUTOBOT_CONFIG_CONFIRM')
    replays = select('AUTOBOT_ORDER_REPLAY')
    passed = (len(roots) == 100 and len(configs) == len(replays) == 3 and
              all(row['expected_sha256'] == row['observed_sha256'] for row in roots) and
              all(row['records'] == 486484 and row['roots'] == 100 for row in replays) and
              all(row['expected_published_sha256'] == row['observed_sha256'] for row in replays[:2]))
    print(json.dumps({'status': 'PASS' if passed else 'FAIL', 'roots': len(roots),
                      'configs': configs, 'replays': replays, 'source_sha256': hashlib.sha256(raw).hexdigest()}, sort_keys=True))
    return int(not passed)


if __name__ == '__main__':
    raise SystemExit(main())
