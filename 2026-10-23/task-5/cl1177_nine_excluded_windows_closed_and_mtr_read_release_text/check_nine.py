"""CL1177: are the nine excluded windows among the sources that the registered AutoBot read of 2026-12-06 opened one by one?
Reads metadata records on the PC only (identifiers, paths, digests, access counts). Opens no scene, no label, no reading.
Prints observed beside expected for every item."""
import hashlib, json, sys
from pathlib import Path

T5 = Path(sys.argv[1]); P = T5 / 'cl436_womd_reader_implementation/s12/records/cl436_formal_presign'
W = T5 / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/indexes'
bad = 0


def say(name, observed, expected):
    global bad
    ok = observed == expected; bad += not ok
    print('PASS' if ok else 'FAIL', name, 'observed', observed, 'expected', expected)


def rows(p):
    return [json.loads(x) for x in p.read_text(encoding='utf-8').splitlines() if x.strip()]


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


excl, first, cached = rows(W / 'EXCLUDED_INPUT_WINDOWS.jsonl'), rows(W / 'stage0/windows.jsonl'), rows(W / 'cache/WINDOWS.jsonl')
nine = [r['scenario_id'] for r in excl]
print('digest excluded', sha(W / 'EXCLUDED_INPUT_WINDOWS.jsonl')); print('digest first list', sha(W / 'stage0/windows.jsonl')); print('digest cached', sha(W / 'cache/WINDOWS.jsonl'))
say('excluded windows, distinct', (len(nine), len(set(nine))), (9, 9))
by = {r['scenario_id']: r for r in first}
pre = {r['scenario_id']: r for r in json.loads((P / 'PRENATIVE_STAGE0_METADATA.json').read_text(encoding='utf-8'))['prenative']}
s1 = json.loads((P / 'SOURCE_S1_METADATA_241.json').read_text(encoding='utf-8'))['locators_without_sha256']
reg = json.loads((P / 'SOURCE_S3_SHA256_REGISTRY_241.json').read_text(encoding='utf-8'))['digests']
rel = json.loads((P / 'issued_20261206/RELEASE.json').read_text(encoding='utf-8')); loc = rel['locators']
say('scenes in the first list, the census, S1, S3 and the issued release', (len(by), len(pre), len(s1), len(reg), len(loc)), (5867,) * 5)
say('the same scene set in all five', len({frozenset(x) for x in (by, pre, s1, reg, loc)}), 1)
say('position in the list equal for every scene', sum(int(pre[k]['superset_index']) == int(by[k]['superset_index']) for k in by), 5867)
say('census marks exactly the nine as native failures', sorted(k for k, r in pre.items() if r['native_failure']) == sorted(nine), True)
say('census marks the rest as cached', sum(bool(r['cached']) for r in pre.values()), 5858)
say('cached list is the rest', {r['window_id'] for r in cached} == set(by) - set(nine), True)
for e in excl:
    k = e['scenario_id']; l = loc[k]
    say('excluded %s: release path names this scene, vehicle as in the first list, digest as registered, position' % k,
        (l['path'].rsplit('_', 1)[-1] == k + '.pkl', l['scenario_id'], str(l['sdc_id']), l['sha256'] == reg[k], int(e['superset_index'])),
        (True, k, str(by[k]['sdc_id']), True, int(by[k]['superset_index'])))
    print('   shard folder', l['path'].split('/')[-2])
shards = {l['path'].split('/')[-2] for l in loc.values()}
say('shard folders over all scenes', len(shards), 20)
term = json.loads((P / 'FORMAL_TERMINAL_241.json').read_text(encoding='utf-8'))
for seed, r in sorted(term['access'].items()):
    say('seed %s: one access, complete' % seed, (r['attempt'], r['complete_records'], r['present']), (1, 1, True))
print('terminal keys', sorted(term))
print('phases', json.dumps(term.get('phases'))[:1500])
print('RESULT', 'PASS' if not bad else 'FAIL', 'failures', bad)
sys.exit(1 if bad else 0)
