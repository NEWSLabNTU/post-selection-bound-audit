"""Everything of the real label process that can be shown without a label: config, code, binding, seals, ledgers' headers, registered values, reader inputs.
The held-out H5 is only looked up by stat.  No release exists, nothing is started, nothing is written.  usage: python -B preflight_real.py CODE_DIR CONFIG SHA"""
import json
import os
import sys
code, p, sha = sys.argv[1:]
sys.path.insert(0, code)
import ho_label as L  # noqa: E402
U = L.U
cfg = U.load_config(p, sha)
m = U.load_modules(cfg, label_side=True)
b, rc = m.READER.REAL, cfg['reader']
res = {'mode real, no stand-in binding, no test section': cfg['mode'] == 'real' and 'standin_binding' not in cfg and 'test' not in cfg,
       'label path is the real one, present (stat only)': rc['h5'] == L.REAL_H5 and os.path.isfile(rc['h5']),
       'reader is bound to this seal': b.a1_manifest_sha256 == cfg['prelabel']['manifest_sha256'],
       'reader keeps approval and H5 binding': b.standin_root is None and b.approval_sha256 == rc['approval_sha256'] == U.sha_file(rc['approval_path']),
       'cache list': U.sha_file(rc['cache_dir'] + '/WINDOWS.jsonl') == rc['cache_windows_sha256'],
       'optional switch off': cfg['write_all_action_errors'] is False}
pop, sealed = U.population(cfg, m)
pre = L.load_prelabel(cfg, pop)
res['seals read, windows'] = pop.n == 4817 and all(len(pre[s]['output_2']) == pop.n for s in U.SYSTEMS)
for s in U.SYSTEMS:
    m.JL.Ledger(m.LED, cfg['ledgers'][str(s)], sealed[s]['bindings']['ledger'], sealed[s]['action_identity'], pop.keys)
res['three ledgers bound to the sealed package'] = True
r = cfg['registered']
res['registered tables complete'] = all(sorted(r['tables'][c]) == ['20261006', '20261007', '20261008', 'average'] for c in ('S-N6', 'N6-C-med')) and len(r['donor_ratio_H']) == 3
for k, v in res.items():
    print('OK     ' if v else 'NOT OK ', k)
print('PASS' if all(res.values()) else 'FAIL')
sys.exit(0 if all(res.values()) else 4)
