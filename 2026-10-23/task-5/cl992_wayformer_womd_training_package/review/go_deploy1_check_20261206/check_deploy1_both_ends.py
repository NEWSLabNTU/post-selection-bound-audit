"""CL992-S3 deploy 1, reviewer check (read-only): every manifest item's PC source hashed now, against the manifest's
expected digest and against the digest 142 printed in #2197 (sha256sum after extraction), plus the `: OK` line count.
Usage: python -I -B -X utf8 check_deploy1_both_ends.py <DEPLOY1_142_MANIFEST.json> <2197 stdout.txt>"""
import hashlib
import json
import re
import sys

m = json.load(open(sys.argv[1], encoding='utf-8'))
out = open(sys.argv[2], encoding='utf-8').read().split('\n')
printed = {}
ok_lines = 0
for line in out:
    g = re.fullmatch(r'([0-9a-f]{64})  (\S+)', line)
    if g:
        printed[g.group(2)] = g.group(1)
    if line.endswith(': OK'):
        ok_lines += 1
bad = 0
for it in sorted(m['items'], key=lambda x: x['name']):
    pc = hashlib.sha256(open(it['src'], 'rb').read()).hexdigest()
    srv = printed.get(it['name'])
    same = pc == it['sha256'] == srv
    bad += not same
    print('%-34s pc==manifest %-5s manifest==142 %-5s' % (it['name'], pc == it['sha256'], it['sha256'] == srv))
print('items', len(m['items']), 'first', m.get('first'), 'printed_on_142', len(printed), 'ok_lines', ok_lines,
      'names_142_not_in_manifest', sorted(set(printed) - {i['name'] for i in m['items']}))
print('RESULT', 'ALL_EQUAL' if bad == 0 and len(printed) == len(m['items']) == ok_lines else 'MISMATCH %d' % bad)
