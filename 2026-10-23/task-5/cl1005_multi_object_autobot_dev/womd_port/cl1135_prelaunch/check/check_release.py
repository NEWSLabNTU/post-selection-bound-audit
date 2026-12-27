"""On 241, label-free: the formal entry's own release gate (wmo_gate.verify_release, frozen v4) on the rehearsal release
and on copies with one field more, one field fewer, and another run root.
usage: check_release.py V4_DIR RELEASE RELEASE_SHA CONFIG_SHA RUN_ROOT LINE_SHA OUT_DIR"""
import json
import os
import sys

V4, REL, REL_SHA, CFG_SHA, ROOT, LINE, OUT = sys.argv[1:]
sys.path.insert(0, V4)
import wmo_common as U  # noqa: E402
import wmo_gate as G  # noqa: E402

os.umask(0o077)
os.makedirs(OUT)
rel = json.load(open(REL, encoding='utf-8'))


def gate(name, doc=None, sha=None):
    p = REL
    if doc is not None:
        p = os.path.join(OUT, name + '.json')
        U.put_json(p, doc)
        sha = U.sha_file(p)
    try:
        r = G.verify_release(p, sha, CFG_SHA, ROOT, LINE)
        return 'accepted, %d locators' % len(r._locators)
    except U.Refused as e:
        return 'refused: %s' % e


fewer = {k: v for k, v in rel.items() if k != 'owner_ruling'}
seen = {'as_generated': gate('as_generated', sha=REL_SHA), 'one_field_more': gate('more', dict(rel, note='x')), 'one_field_fewer': gate('fewer', fewer),
        'another_run_root': gate('root', dict(rel, run_root=ROOT + '_x')), 'wrong_digest': gate('wrong', sha='0' * 64), 'fields': sorted(rel)}
want = {'as_generated': 'accepted, 5867 locators', 'one_field_more': 'refused: release fields, purpose or mode', 'one_field_fewer': 'refused: release fields, purpose or mode',
        'another_run_root': 'refused: release names another run root', 'wrong_digest': 'refused: release absent or digest mismatch', 'fields': sorted(G.RELEASE_KEYS)}
for k in want:
    print(k, '| expected', want[k], '| observed', seen[k], '|', 'OK' if seen[k] == want[k] else 'DIFFERENT')
print('CHECK_RELEASE', 'PASS' if seen == want else 'FAIL')
