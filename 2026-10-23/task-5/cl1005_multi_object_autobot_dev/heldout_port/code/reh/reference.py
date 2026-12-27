"""What the registered analysis code gives on the synthetic labels: the reference tables of Q-5 and Q-9, and check Q-4.
Uses join_labels.label_system, postlabel_analysis.analyze and join_supp.run unchanged; nothing of ho_core makes a reference.
usage: python -I -B reference.py CODE_DIR LABEL_CONFIG STANDIN_ROOT OUT_DIR"""
import importlib
import json
import math
import os
import sys
code, cfg_path, root, out = sys.argv[1:]
sys.path.insert(0, code)
import numpy as np  # noqa: E402
import ho_common as U  # noqa: E402
os.umask(0o077)
cfg = json.load(open(cfg_path))
m = U.load_modules(cfg, label_side=True)
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
pop, sealed = U.population(cfg, m)
y = np.load(root + '/labels.npz')['y']
n = pop.n
ctx = type('Ctx', (), {})()
ctx.C240, ctx.C247, ctx.C253, ctx.CL485 = (importlib.import_module(x) for x in ('cl240_core', 'cl247_core', 'cl253_core', 'cl485_core'))
ctx.DB, ctx.PA, ctx.SI, ctx.PC, ctx.RP = m.DB, m.PA, m.SI, m.AGG, sys.modules['cl162reg.report']
jr, js = importlib.import_module('join_registered'), importlib.import_module('join_supp')
ctx.pop, ctx.sids, ctx.y, ctx.valid, ctx.reporter, ctx.reporter_fn = pop, U.SYSTEMS, y, np.ones(n, bool), None, jr.reporter
ctx.actions = [sealed[s]['actions'] for s in U.SYSTEMS]
ctx.ledgers, ctx.rows, ctx.unavail, ctx.meta, ctx.labels, ctx.arms, ctx.lab = [], [], [], [], [], [], []
q4 = {}
bent = y.copy()
at = 1234
bent[at, 17, 0] += 0.001
for i, s in enumerate(U.SYSTEMS):
    led = m.JL.Ledger(m.LED, cfg['ledgers'][str(s)], sealed[s]['bindings']['ledger'], sealed[s]['action_identity'], pop.keys)
    rows, un, meta = m.JL.prelabel_system(pop, s, ctx.actions[i], led)
    labels, arms, lab = m.JL.label_system(pop, i, ctx.actions[i], led, meta, rows, y, ctx.valid)
    for a, b in zip((ctx.ledgers, ctx.rows, ctx.unavail, ctx.meta, ctx.labels, ctx.arms, ctx.lab), (led, rows, un, meta, labels, arms, lab)):
        a.append(b)
    A = ctx.actions[i]
    src = {'S0': A['S0'], 'C-med': A['C_med'], 'N6': A['N6']['output'], 'S': A['S']['output']}
    mine, wrong = m.W.losses(pop, y, src), m.W.losses(pop, bent, src)
    q4[str(s)] = {k: {'windows': n, 'different': int((mine[k] != arms[k]).sum()), 'one_frame_wrong_different': [int(x) for x in np.flatnonzero(wrong[k] != arms[k])]} for k in src}
    print(U.now(), s, json.dumps(q4[str(s)]), flush=True)
reg = jr.contrasts_and_theta(ctx)
supp, skipped = js.run(ctx)
tables = {c: {s: {k: v[k] for k in ('point', 'day', 'cluster')} for s, v in U.plain(reg['tables'][c]).items()} for c in ('S-N6', 'N6-C-med')}
ref = {'tables': tables, 'donor_ratio_H': {str(s): supp['a'][str(s)]['H']['ratio']['theta'] for s in U.SYSTEMS}}
U.put_json(out + '/registered_standin.json', ref)
bad = json.loads(json.dumps(U.plain(ref)))
v = bad['tables']['N6-C-med']['20261007']['point']
bad['tables']['N6-C-med']['20261007']['point'] = math.nextafter(v, math.inf)
U.put_json(out + '/registered_altered.json', bad)
good = all(x['different'] == 0 and x['one_frame_wrong_different'] == [at] for q in q4.values() for x in q.values())
U.put_json(out + '/Q4.json', {'pass': good, 'systems': q4, 'supplementary_skipped': skipped, 'altered_window': at, 'finished': U.now()})
print(U.now(), 'Q-4 pass', good, 'skipped', skipped, 'ratio', json.dumps(ref['donor_ratio_H']), flush=True)
sys.exit(0 if good else 4)
