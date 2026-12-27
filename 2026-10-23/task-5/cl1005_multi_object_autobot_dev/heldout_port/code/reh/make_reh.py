"""Rehearsal configs on the server: the base stand-in config plus one test section each.  usage (server): python -I -B make_reh.py BASE ALTERED_REGISTERED OUT_DIR H5"""
import hashlib, json, os, sys
base, alt, out, h5 = sys.argv[1:]
os.umask(0o077)
mark = '/home/thsxw/cl131/cl1005_multiobj/heldout/tmp/crash_once_e'
cases = {'a': ({'child': {'probe_label': h5}}, {'write_all_action_errors': True}),
         'b': ({}, {'registered': json.load(open(alt, encoding='utf-8'))}),
         'c': ({'fail_at': 'descriptive_forwards'}, {}),
         'd': ({'donor_stream': [20261208, 8]}, {}),
         'e': ({'child': {'crash_after': 2000, 'crash_once_marker': mark}, 'fail_optional': True}, {'write_all_action_errors': True})}
for k, (test, more) in cases.items():
    c = dict(json.load(open(base, encoding='utf-8')), **more)
    if test:
        c['test'] = test
    p = '%s/reh_%s.json' % (out, k)
    with open(p, 'x', encoding='utf-8') as f:
        f.write(json.dumps(c, indent=1, sort_keys=True, ensure_ascii=False) + '\n')
    print(k, hashlib.sha256(open(p, 'rb').read()).hexdigest())
