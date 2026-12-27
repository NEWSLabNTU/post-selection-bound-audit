import json, sys
R = 'results/v4/'
J = lambda p: json.load(open(R + p, encoding='utf-8'))
print('== chain'); print(open(R + 'chain_v4.log', encoding='utf-8').read()[-2600:])
print('== mustfail')
for k in ('slot', 'candidate', 'scene'): print(json.dumps(J('free_v4_mustfail/MUSTFAIL_20261008_miswire_%s.json' % k))[:900])
b = J('BATCH_EFFECT_v4.json')
print('== batch', b['child_failures'], b['finished'])
for nm, v in b['pooled'].items(): print('%-18s' % nm, v)
for s, v in b['seeds'].items():
    print(s, {k: x for k, x in v.items() if k not in ('effect', 'picked_positions')})
    for nm in ('all_combinations', 'S_2', 'S_3', 'S_5', 'S_all'): print('   ', nm, v['effect'].get(nm))
print('== rehearsal')
for f in ('rehearsal_v4/REHEARSAL_child_full.json', 'rehearsal_v4_child_b/REHEARSAL_child.json', 'rehearsal_v4/REHEARSAL_child_dead_fallback_k1_label_fails_log_release.json'):
    d = J(f); print(f, 'pass', d['pass'], d['finished'])
    for nm, c in d['checks'].items(): print('  check', nm, all(c.values()), [k for k, v in c.items() if not v])
    for nm, c in d['cases'].items(): print('  case', nm, {k: c[k] for k in ('rc', 'expected_rc', 'outcome', 'category', 'stage', 'detail', 'label_openings', 'access_records', 'log_events', 'main', 'descriptive', 'seconds')})
print('== recompute', open(R + 'rehearsal_v4/RECOMPUTE_20261007.json').read())
m = J('rehearsal_v4/full/root/RESULTS_MAIN.json'); print('== main timing', m['timing'], m['acted'], json.dumps(m['checks']))
d = J('rehearsal_v4/full/root/RESULTS_DESCRIPTIVE.json'); print(d['timing'], json.dumps(d['new_forwards_per_scene'])[:1500], d['stored_menu_forwards'])
print('== events'); print(open(R + 'rehearsal_v4/full/stdout.txt', encoding='utf-8').read())
print('== access'); print(open(R + 'rehearsal_v4/full/ACCESS_LOG.jsonl', encoding='utf-8').read()); print(open(R + 'rehearsal_v4/full/root/run/ACCESS_20261212.jsonl', encoding='utf-8').read())
print(open(R + 'debug4/unittest.txt', encoding='utf-8').read()[-400:])
