"""Print report table rows (first 8 and last 8 hex of each digest, bytes) from the end-read record's digest list.
Reads only the local saved record; prints one markdown row per file line of the form '<64 hex> <bytes> ./<name>'.
usage: python -I -B tools/digest_rows_01.py records/ssh_6495_stdout.txt
"""
import re
import sys

ROW = re.compile(r'^([0-9a-f]{64}) (\d+) \./(\S+)$')
with open(sys.argv[1], encoding='utf-8') as handle:
    for number, line in enumerate(handle, 1):
        match = ROW.match(line.rstrip('\n'))
        if match:
            digest, size, name = match.groups()
            print('| `%s` | %s…%s | %s | line %d |' % (name, digest[:8], digest[-8:], size, number))
