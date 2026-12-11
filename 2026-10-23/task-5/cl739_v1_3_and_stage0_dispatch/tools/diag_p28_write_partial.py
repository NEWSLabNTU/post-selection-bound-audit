"""CL739 supplement 08 diagnostic (not a check; prints raw values only): the write and partial injections with the
default section-3 time limit, and which output files differ from an uninjected identity run (P_del, CL162 fixture).
usage (from v1_3_r4/code): python -B ../../tools/diag_p28_write_partial.py"""
import json
import os
import sys
import tempfile

sys.path.insert(0, os.getcwd())
from tests.test_cl739_supp08_r2 import run_entry, same_05, CODE, NAME     # noqa: E402
from tests import test_cl739_r2 as T2                                     # noqa: E402

tmp = tempfile.mkdtemp(prefix='cl739diag_')
feat, labdir, ids = T2.make_fixture_739(tmp)
feas = os.path.join(tmp, 'feas.md')
open(feas, 'w', encoding='utf-8').write('CL739-FAMILY2 G_direct: 可行\nCL739-FAMILY2 P_del: 可行\n')


def args(out, extra=()):
    return ['--features', feat, '--labels', labdir, '--object-ids', ids,
            '--matched', os.path.join(T2.INPUTS, 'development_v2_matched_recordings.csv'),
            '--stat-inference', os.path.join(T2.INPUTS, 'stat_inference.py'), '--out', out, '--timing', out + '.t.json',
            '--delta', T2.DELTA, '--policy', 'P_del', '--family', '1', '--draw', '0', '--form', 'del', '--level', '0',
            '--budgets', T2.BUD, '--threads', '1', '--band-replicates', '200', '--feasibility-record', feas] + list(extra)


ref = os.path.join(tmp, 'ref')
print('ref rc', run_entry(CODE, args(ref))[0])
for mode in ('write', 'partial'):
    o = os.path.join(tmp, mode)
    rc, so, err = run_entry(CODE, args(o, ['--test-inject', 's07:' + mode]))
    diff, extra = same_05(ref, o)
    f = os.path.join(o, NAME)
    d = json.load(open(f, encoding='utf-8')) if os.path.isfile(f) else None
    cr = json.load(open(os.path.join(ref, 'CONFIG.json'), encoding='utf-8'))
    cn = json.load(open(os.path.join(o, 'CONFIG.json'), encoding='utf-8'))
    keys = sorted(k for k in set(cr) | set(cn) if cr.get(k) != cn.get(k))
    mr = json.load(open(os.path.join(ref, 'MANIFEST.json'), encoding='utf-8'))
    mn = json.load(open(os.path.join(o, 'MANIFEST.json'), encoding='utf-8'))
    mkeys = sorted(k for k in set(mr) | set(mn) if mr.get(k) != mn.get(k))
    print(mode, 'rc', rc, 'differing_files', diff, 'extra_files', extra, 'CONFIG_keys_differing', keys,
          'MANIFEST_entries_differing', mkeys, 'status', d and d['status'], 'failed_stage', d and d.get('failed_stage'),
          'error', d and d.get('error'), 'elapsed_s', d and d.get('elapsed_s'))
print('tmp', tmp)
