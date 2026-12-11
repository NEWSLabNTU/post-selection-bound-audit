"""CL999G supplement 03: append entry 83 to the cl149 dev access log, and nothing else (owner ruling 2026-12-08 20:42).

usage: python -I -B append_log_83.py LOG reserve|close

reserve: refuses unless the last entry is entry 82 (heading '## 第 82 条' and a last line that is a 'closed' event with
         number 82) and no entry 83 exists; then appends a blank line, the heading of entry 83 and one
         reserved_before_open JSON line.
close:   refuses unless the last line is this tool's reserved_before_open line for entry 83 (same fields); then appends
         one closed JSON line with the same fields and a new timestamp.
The JSON lines follow entries 81 and 82: one object per line, keys sorted, ', ' and ': ' separators, ASCII.
Prints the file sha256 before and after.  The file is only ever opened for reading and in append mode.
"""
import datetime
import hashlib
import json
import re
import sys

NUMBER = 83
HEADING = '## 第 83 条（CL999G，ho7b_reader_dev_control）'
FIELDS = {
    'number': NUMBER,
    'purpose': 'ho7b_reader_dev_control',
    'registration_sha256': 'dffb3fe8560b894dd9c6ccd89d581bae7a0475cbe0f020da2c8d6fd0e8afac8c',
    'request_record_sha256': '1c5f1fe541641ea5275b81a61004931e85b955450a3cf592f6c6153614d5981b',
    'ruling_record_sha256': 'e89b2b1c499f760a691c8a83da66c021a791a67d5f5fe18bba59ebedce1e0638',
    'script_sha256': '19f627426d9051cbd5f6393927a8efbd3b76aba84f80c9b586d8567058426464',
    'split': 'dev',
    'task': 'CL999G supplement 03 dev positive control (owner ruling 2026-12-08 20:42)',
}


class Refused(Exception):
    pass


def line_for(event):
    body = dict(FIELDS, event=event, timestamp=datetime.datetime.now().astimezone().isoformat())
    return json.dumps(body, sort_keys=True, ensure_ascii=True)


def check_reserve(text):
    if not text.endswith('\n'):
        raise Refused('log does not end with a newline')
    if re.search(r'(?m)^## 第 83 条', text) or '"number": 83' in text:
        raise Refused('entry 83 already present')
    headings = re.findall(r'(?m)^## 第 (\d+) 条', text)
    if not headings or headings[-1] != '82':
        raise Refused('last heading is not entry 82: %s' % (headings[-1] if headings else 'none'))
    last = json.loads(text.rstrip('\n').split('\n')[-1])
    if last.get('event') != 'closed' or last.get('number') != 82:
        raise Refused('last line is not the closed event of entry 82')


def check_close(text):
    if not text.endswith('\n'):
        raise Refused('log does not end with a newline')
    lines = text.rstrip('\n').split('\n')
    last = json.loads(lines[-1])
    if last.get('event') != 'reserved_before_open':
        raise Refused('last line is not a reserved_before_open event')
    if any(last.get(k) != v for k, v in FIELDS.items()) or set(last) != set(FIELDS) | {'event', 'timestamp'}:
        raise Refused('last line is not this tool\'s entry 83 reservation')
    if lines[-2] != HEADING:
        raise Refused('line before the reservation is not the entry 83 heading')


def main(argv):
    if len(argv) != 3 or argv[2] not in ('reserve', 'close'):
        print(__doc__.strip().split('\n')[2])
        return 3
    path, mode = argv[1], argv[2]
    with open(path, 'rb') as handle:
        raw = handle.read()
    print('before sha256 %s bytes %d' % (hashlib.sha256(raw).hexdigest(), len(raw)))
    text = raw.decode('utf-8')
    if '\r' in text:
        print('REFUSED: log contains CR characters')
        return 2
    try:
        if mode == 'reserve':
            check_reserve(text)
            add = '\n' + HEADING + '\n' + line_for('reserved_before_open') + '\n'
        else:
            check_close(text)
            add = line_for('closed') + '\n'
    except (Refused, ValueError) as exc:
        print('REFUSED: %s' % exc)
        return 2
    with open(path, 'ab') as handle:
        handle.write(add.encode('utf-8'))
    with open(path, 'rb') as handle:
        after = handle.read()
    if after[:len(raw)] != raw or after[len(raw):] != add.encode('utf-8'):
        print('APPEND CHECK FAIL')
        return 4
    print('appended %d bytes (%s)' % (len(add.encode('utf-8')), mode))
    print('after sha256 %s bytes %d' % (hashlib.sha256(after).hexdigest(), len(after)))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
