"""make_fill on made-up logs of finished runs, in a folder of its own: every open place must be filled, and a wrong receipt or a failed check must stop it."""
import json, re, shutil, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent
T = H / 'trial/fill_test'
shutil.rmtree(T, ignore_errors=True)
(T / 'exec').mkdir(parents=True)
src = (H / 'make_fill.py').read_text(encoding='utf-8')
src = src.replace("H = Path(__file__).resolve().parent\n", "H = Path(__file__).resolve().parent\nHH = Path(%r)\n" % str(H)).replace("sys.path.insert(0, str(H.parent / 'scoring_prelaunch'))", "sys.path.insert(0, str(HH.parent / 'scoring_prelaunch'))")
(T / 'make_fill.py').write_text(src, encoding='utf-8')
shutil.copytree(H / 'records', T / 'records')
small = (H / 'records/small_s06_b.log').read_text(encoding='utf-8')
W = {'06': '55270a18e161d05f983f783f0fb9f826156647523d161fa15573b23c7dc2a505', '07': '94593ef5a523dd70ba0dfb484a8fd61850a28f092e66b9d811848cd41f3bf711'}
for s in W:
    (T / ('records/full_s%s.log' % s)).write_text(re.sub(r'(?m)^PACKING_RECEIPT .*$', 'PACKING_RECEIPT ' + W[s], small) + 'REHEARSE_RC 0\n2026-12-26T01:00:00+08:00 FULL_END\n', encoding='utf-8')
    (T / ('records/disp_s%s.log' % s)).write_text('x\nDISPOSITIONS 202610%s PASS 16/16\n' % s, encoding='utf-8')
c = [x for x in (H / 'records/chain.log').read_text(encoding='utf-8').splitlines() if not any(w in x for w in ('FIT_RECEIPT', ' COST ', ' PASS ', ' FAIL ', 'RESULT', 'CHAIN_'))]          # the finished lines of the real run are left out; the made-up ones below stand for them
c += ['  2785 FIT_RECEIPT 20261006 SUCCESS 0 seconds 1826', '  2784 FIT_RECEIPT 20261008 SUCCESS 0 seconds 1777', '  5008 FIT_RECEIPT 20261007 SUCCESS 0 seconds 1317', '   900 COST apply good rc 0 seconds 900', '  1000 PASS run good rc 0 ']
c += ['  1100 PASS A9 refuses case%d rc 2' % i for i in range(5)] + ['  1200 PASS SELFTEST fault%d is seen []' % i for i in range(5)] + ['  1200 FAIL SELFTEST top1 = kept position 0 is seen {}'] + ['  2000 COST apply good_five_workers rc 0 seconds 800', '  3000 COST join join_r1_good rc 0 seconds 610', '  3600 COST join join_r2_good rc 0 seconds 620']
c += ['RESULT: FAIL SELFTEST top1 = kept position 0 is seen', 'CHAIN_RC 1', 'CHAIN_END']
u = ['  90 PASS S1 the fault as first written changes nothing on this ledger x', "  90 PASS S2 SELFTEST a is seen windows whose reference trajectory really changed 2915; seen {'S0': 2915, 'C_med': 2915}", "  90 PASS S3 SELFTEST b is seen windows whose reference trajectory really changed 2430; seen {'S0': 2430}"]
u += ['  4000 PASS J%d words 5126340 actions' % i for i in range(1, 5)] + ['  4000 FAIL J5 the endpoint numbers are marked descriptive and stay out of the statistics ', 'RESULT: FAIL J5 the endpoint numbers are marked descriptive and stay out of the statistics', 'SUP_RC 1', 'SUP_END']
shutil.copyfile(H.parent / 'site241/out/d10_sup02_01.txt', T / 'records/sup2.log')
(T / 'records/sup.log').write_text('\n'.join(u) + '\n', encoding='utf-8')
(T / 'records/kept.log').write_text(''.join('COUNT prod_formal_s0%d windows 2915 actions 2563170 | kept position 0 is not the top-1 0 | stored top1 differs from the recomputed one 0 | largest probability shared by several 0 | kept position 1 is not the top-1 2563170\n' % i for i in (6, 7)) + 'COUNT_END\n', encoding='utf-8')
(T / 'records/chain.log').write_text('\n'.join(c) + '\n', encoding='utf-8')
(T / 'records/watch241.txt').write_text('host: 1 2 3 free  265G mem 92\nhost: 1 2 3 free  251G mem 92\nhost: 1 2 3 free  251G mem 92\n', encoding='utf-8')
run = lambda: subprocess.run([sys.executable, '-B', str(T / 'make_fill.py')], capture_output=True, text=True, encoding='utf-8', errors='replace')
r = run()
print(r.stdout, r.stderr[-900:])
d = json.loads((T / 'FILL.json').read_text(encoding='utf-8'))
print('PASS' if d['_todo'] == [] else 'FAIL', 'nothing open', d['_todo'])
need = set(re.findall(r'(?<!\{)\{([A-Z][A-Z0-9_]*)\}', ''.join((H / n).read_text(encoding='utf-8') for n in ('DRAFT_REPORT.md', 'DRAFT_WALK_r2.md', 'DRAFT_EVIDENCE_r2.md'))))
print('PASS' if need <= set(d) | {'NOW'} else 'FAIL', 'every place filled', sorted(need - set(d) - {'NOW'}))
for k in ('FULL_LINE', 'FULL06', 'COST_ROWS', 'CHAIN_LINE', 'CHAIN_TABLE', 'DISP241', 'DISK', 'REFUSALS'):
    print(k, ':', d.get(k))
bad = 0
import importlib.util
spec = importlib.util.spec_from_file_location('doclib', H.parent / 'scoring_prelaunch/doclib.py'); lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
for cid, kind, path, *rest in d['_claims_report']:
    if kind == 'output':
        n = sum(bool(re.search(rest[0], x)) for x in lib.lines(lib.T5 / path))
        if n != rest[1] or '|' in rest[0]:
            bad += 1; print('CLAIM', cid, n, rest)
print('PASS' if not bad else 'FAIL', 'every claim finds its lines')
f = T / 'records/full_s07.log'; keep = f.read_text(encoding='utf-8')
f.write_text(keep.replace(W['07'], '0' * 64), encoding='utf-8'); print('PASS' if run().returncode else 'FAIL', 'a wrong packing receipt stops it'); f.write_text(keep, encoding='utf-8')
g = T / 'records/chain.log'; keep = g.read_text(encoding='utf-8')
g.write_text(keep + '  5 FAIL J9 x\n', encoding='utf-8'); print('PASS' if run().returncode else 'FAIL', 'a second failed check stops it'); g.write_text(keep, encoding='utf-8')
g = T / 'records/sup.log'; keep = g.read_text(encoding='utf-8')
g.write_text(keep.replace("'S0': 2430", "'S0': 2429"), encoding='utf-8'); print('PASS' if run().returncode else 'FAIL', 'a fault seen in one window too few stops it')
g.write_text(keep.replace('PASS J3', 'FAIL J3'), encoding='utf-8'); print('PASS' if run().returncode else 'FAIL', 'a failed comparison in the supplement stops it'); g.write_text(keep, encoding='utf-8')
g = T / 'records/sup2.log'; keep = g.read_text(encoding='utf-8')
g.write_text(keep.replace('PASS T4', 'FAIL T4').replace('RESULT: PASS', 'RESULT: FAIL T4'), encoding='utf-8'); print('PASS' if run().returncode else 'FAIL', 'a failed condition of supplement 02 stops it'); g.write_text(keep, encoding='utf-8')
g = T / 'records/kept.log'; g.write_text(g.read_text(encoding='utf-8').replace('is not the top-1 0 |', 'is not the top-1 1 |', 1), encoding='utf-8'); print('PASS' if run().returncode else 'FAIL', 'one action with another first choice stops it')
