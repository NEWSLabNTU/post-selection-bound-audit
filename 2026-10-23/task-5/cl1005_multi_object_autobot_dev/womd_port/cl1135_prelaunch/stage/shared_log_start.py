"""Append the START line of the one WOMD multi-object opening to the shared access log on the PC (dispatch CL1135, P-9).
usage: python -B shared_log_start.py LOG OWNER_RULING_SHA256 [HEADING]
The log's old bytes must stay a prefix of the new file.  Prints only the line added, its SHA-256 (without the line end)
and the log's digests; nothing of the old content.  HEADING: one optional text line in front (entry number)."""
import datetime
import hashlib
import json
import os
import re
import sys

PURPOSE = 'CL1005-WOMD-multi-object-single-read'


def no(t):
    print('NOT WRITTEN: ' + t)
    sys.exit(3)


def mine(data, purpose):
    out = []
    for x in data.decode('utf-8', 'replace').splitlines():
        if x.startswith('{') and purpose in x:
            try:
                d = json.loads(x)
            except ValueError:
                no('a line of this purpose does not parse')
            if d.get('purpose') == purpose:
                out.append(d.get('kind'))
    return out


def append(log, line, heading):
    with open(log, 'rb') as f:
        old = f.read()
    add = (b'' if old.endswith(b'\n') or not old else b'\n') + ((heading + '\n').encode('utf-8') if heading else b'') + (line + '\n').encode('utf-8')
    with open(log, 'ab') as f:
        f.write(add)
        f.flush()
        os.fsync(f.fileno())
    with open(log, 'rb') as f:
        new = f.read()
    print('old log sha256:', hashlib.sha256(old).hexdigest())
    print('new log sha256:', hashlib.sha256(new).hexdigest())
    print('old bytes are a prefix, only this was added:', new == old + add)
    print('LINE', line)
    print('LINE_SHA256', hashlib.sha256(line.encode('utf-8')).hexdigest())
    return 0 if new == old + add else 4


def main():
    if len(sys.argv) not in (3, 4) or not re.fullmatch('[0-9a-f]{64}', sys.argv[2]):
        no('arguments: LOG OWNER_RULING_SHA256 [HEADING]')
    log, ruling, heading = sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) == 4 else ''
    if not os.path.isfile(log) or '\n' in heading:
        no('log absent or heading with a line break')
    with open(log, 'rb') as f:
        kinds = mine(f.read(), PURPOSE)
    if kinds.count('start') != kinds.count('end'):
        no('a start line of this purpose has no end line')
    line = json.dumps({
        'kind': 'start', 'time': datetime.datetime.now().astimezone().isoformat(timespec='seconds'), 'purpose': PURPOSE,
        'what': 'AutoBot WOMD multi-object supplementary analysis: one scan of the WOMD evaluation labels for seeds 20261006, 20261007, 20261008 together; labels stay in the memory of one process',
        'host': '241', 'run_root': '/home/thsxw/cl131/cl1005_multiobj/womd/formal/root', 'scenarios': 5867,
        'deploy_sha256': 'c870ea671892d7ed1a2df2c4b809cb251d54ce3715c436e1d327d080ef3cec73',
        'config_sha256': '071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77',
        'owner_ruling_sha256': ruling, 'openings_allowed': 1}, ensure_ascii=False)
    return append(log, line, heading)


if __name__ == '__main__':
    sys.exit(main())
