"""Collect local package and historical report evidence without any server call."""
import hashlib
import json
import pathlib
import re
import sys


HERE = pathlib.Path(__file__).resolve().parent
S12 = HERE.parents[2]


def sha(path):
    with path.open('rb') as stream:
        digest = hashlib.sha256()
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def compare(name, have, expected):
    print(f'{name} | observed {have!r} | expected {expected!r}', flush=True)
    if have != expected:
        raise SystemExit(f'FAIL {name}')


def one(rx, text):
    hits = re.findall(rx, text, re.M)
    if len(hits) != 1:
        raise SystemExit(f'FAIL expected one match for {rx!r}, got {len(hits)}')
    return hits[0]


build = (S12 / 'records/B01_build_dev33_r2.txt').read_text(encoding='utf-8')
stage = S12 / 'stage'
for filename in ('dev33.tar', 'dev33.tar.sha256', 'dev33_vs_dev32.diff'):
    want = one(rf'^{re.escape(filename)} ([0-9a-f]{{64}})$', build)
    compare(filename, sha(stage / filename), want)
members = (stage / 'dev33.tar.sha256').read_text(encoding='utf-8').splitlines()
compare('member manifest header', members[0].split(), [sha(stage / 'dev33.tar'), 'dev33.tar'])
member_map = {line[66:]: line[:64] for line in members[1:] if line}
compare('listed members', (len(members[1:]), len(member_map)), (97, 97))
amendment = 'governing/projection_sign/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md'
compare('r3 package member', sha(stage / 'dev33' / amendment), member_map[amendment])
compare('r3 source copy', sha(S12 / 'src' / pathlib.Path(amendment).name), member_map[amendment])

receipt = (S12 / 'records/POLL_20261123_093829.txt').read_text(encoding='utf-8')
compare('historical part-1 and part-2 markers', [m for m in ('t33/DONE', 't33s/PART2_DONE')
        if re.search(rf'^present {re.escape(m)}\s*$', receipt, re.M)], ['t33/DONE', 't33s/PART2_DONE'])
totals = [(title, int(n), int(f)) for title, n, f in
          re.findall(r'^## (.*): compared (\d+), failed (\d+)$', receipt, re.M)]
compare('printed historical failed totals', [f for _, _, f in totals], [0] * len(totals))
for title, n, failed in totals:
    print(f'Historical {title} | {n} compared, {failed} failed', flush=True)

dev32 = (S12 / 'records/SSH_r19r2_fetch_dev32_formal.txt').read_text(encoding='utf-8')
run = json.loads(one(r'^-- t11/runs/formal/RUN.json[^\n]*\n([\s\S]*?)^<<\s*$', dev32))
for key, step in run['steps'].items():
    phase = 'projection_sign_joint.run' if key == 'joint' else 'projection_sign.run'
    marks = one(rf'^-- t11/runs/formal/marks_{key}\.jsonl[^\n]*\n([\s\S]*?)^<<\s*$', dev32)
    arms = {}
    for line in marks.splitlines():
        if line.startswith('{'):
            entry = json.loads(line)
            if entry.get('name') == 'arms.run':
                arms[entry['event']] = entry['hwm']
    if arms:
        compare(f'{key} dev32 arms high-water end', arms['end'], step['phases']['arms.run']['peak_upper'])
    print('DEV32_MEMORY ' + json.dumps(dict(step=key, rc=step['rc'], sampled_peak=step['sampled_peak'],
                                             maxrss=step['maxrss'], s1_phase=step['phases'][phase],
                                             arms_hwm=arms,
                                             arms_exact=step['phases'].get('arms.run', {}).get('exact'))), flush=True)

print('Report input checks passed.', flush=True)
