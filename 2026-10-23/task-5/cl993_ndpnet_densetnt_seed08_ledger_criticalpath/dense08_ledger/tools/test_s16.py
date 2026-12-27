"""Own tooling checks for CL1017-16 on the PC (no server). Usage: <python> -B test_s16.py <out (new)>
Syntax (Git bash -n by absolute path, ast), launch08_05 threshold, real-config bindings, and the decision functions of
chain133_08.py and handoff118_08.py on temporary folders: must-pass and single-field must-fail cases."""
import ast, hashlib, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

D = Path(__file__).resolve().parents[1]
SW = D / 'server_waiter'; G = SW / 'gen'
sys.path.insert(0, str(SW))
import chain133_08 as C, handoff118_08 as H  # noqa: E402
GIT_BASH = Path(r'C:\Program Files\Git\usr\bin\bash.exe')
res = []


def rec(name, good, detail=''):
    res.append((good, f'{"PASS" if good else "FAIL"} {name} {detail}'.rstrip()))


def sha(b):
    return hashlib.sha256(b).hexdigest()


shs = [D / 'scripts_r2/launch08_05.sh', SW / 'standin_launch08.sh', SW / 'standin_read08.sh'] + sorted(G.glob('*.sh'))
for p in shs:
    r = subprocess.run([str(GIT_BASH), '-n', p.as_posix()], capture_output=True, text=True)
    rec(f'bash -n {p.name}', r.returncode == 0, r.stderr.strip()[:200])
    m = re.search(r"<<'PY'\n(.*?)\nPY\n", p.read_text(encoding='utf-8'), re.S)
    if m:
        ast.parse(m.group(1)); rec(f'ast heredoc {p.name}', True)
for p in (SW / 'chain133_08.py', SW / 'handoff118_08.py'):
    ast.parse(p.read_text(encoding='utf-8')); rec(f'ast {p.name}', True)
l5 = (D / 'scripts_r2/launch08_05.sh').read_text(encoding='utf-8')
rec('launch08_05 threshold 4927, free assertion kept, no own-account block',
    'THRESHOLD_FREE_MIB = 4927 ' in l5 and l5.count('assert free_mib >= THRESHOLD_FREE_MIB') == 1 and 'assert not blocked' not in l5)
real = json.loads((G / 'chain133_real.json').read_text())
h = json.loads((G / 'handoff118_real.json').read_text())
rec('real 133 config binds launch08_05 digest', real['launch']['sha256'] == sha((D / 'scripts_r2/launch08_05.sh').read_bytes()))
rec('real 133 checkpoint/runtime dirs equal launch08_05 paths',
    real['checkpoint_dir'] == '/var/tmp/thsxw_dense08_root_20261211/checkpoints/densetnt/20261008'
    and "root / 'checkpoints/densetnt/20261008'" in l5 and real['runtime_dir'].endswith('runtime/full_densetnt_20261008')
    and "r = root / 'runtime/full_densetnt_20261008'" in l5)
rec('real intervals <= 300 s and cap 2026-12-14 12:00', real['interval_s'] <= 300 and h['interval_s'] <= 300
    and real['cap'] == h['cap'] == '2026-12-14T12:00:00+08:00' and 'cap_after_s' not in real and 'cap_after_s' not in h)
rec('real override none, threshold 4927', real['free_mib_override'] is None and real['threshold_free_mib'] == 4927)
od = re.search(r"20261008:'([0-9a-f]{64})'", (D / 'entry_s08/predict_ledger_133.py').read_text(encoding='utf-8')).group(1)
rec('expected order digest = entry_s08', real['expected']['run']['order_sha256'] == h['expected']['run']['order_sha256'] == od)
rec('real 118 sources and handoff dir', h['source_receipt'].endswith('formal_20261008_gpu0/formal_20261008.complete.json')
    and h['source_weight'].endswith('formal_20261008_gpu0/formal_20261008/last.pt') and h['handoff_dir'] == real['handoff_dir'])

tmp = Path(tempfile.mkdtemp(prefix='s16_'))
try:
    w = os.urandom(4096); exp = real['expected']
    good_rec = dict(exit_code=0, epoch=30, adam_max_step=727320, run=exp['run'], checkpoint_sha256=sha(w), bytes=len(w))
    rec('118 check_receipt valid', all(c['ok'] for c in H.check_receipt(json.dumps(good_rec).encode(), len(w), sha(w), exp)))
    bad_rec = dict(good_rec, checkpoint_sha256=('0' if sha(w)[0] != '0' else '1') + sha(w)[1:])
    r = H.check_receipt(json.dumps(bad_rec).encode(), len(w), sha(w), exp)
    rec('118 check_receipt one-char digest change fails', [c['name'] for c in r if not c['ok']] == ['checkpoint_sha256 equals weight digest'])
    for field, val in (('exit_code', 1), ('epoch', 29), ('adam_max_step', 727319)):
        r = H.check_receipt(json.dumps(dict(good_rec, **{field: val})).encode(), len(w), sha(w), exp)
        rec(f'118 check_receipt {field} changed fails', [c['name'] for c in r if not c['ok']] == [field])
    H.write_new(tmp / 'x.bin', b'abc')
    try:
        H.write_new(tmp / 'x.bin', b'abc'); rec('118 write_new refuses an existing name', False)
    except FileExistsError:
        rec('118 write_new refuses an existing name', True)

    def handoff(dirname, receipt):
        d = tmp / dirname; d.mkdir()
        rb = json.dumps(receipt).encode()
        (d / 'last.pt').write_bytes(w); (d / 'formal_20261008.complete.json').write_bytes(rb)
        (d / 'handoff.json').write_text(json.dumps(dict(weight_name='last.pt', receipt_name='formal_20261008.complete.json',
                                                        weight_bytes=len(w), weight_sha256=sha(w), receipt_bytes=len(rb), receipt_sha256=sha(rb))))
        return d
    cfg = dict(real, entry_path=str(D / 'entry_s08/predict_ledger_133.py'), checkpoint_dir=str(tmp / 'ck'))
    (tmp / 'none').mkdir()
    rec('133 handoff absent', C.handoff_state(dict(cfg, handoff_dir=str(tmp / 'none')))[0] == 'absent')
    st, info = C.handoff_state(dict(cfg, handoff_dir=str(handoff('ok', good_rec))))
    rec('133 handoff valid -> ok', st == 'ok', str(info if st != 'ok' else ''))
    st, info = C.handoff_state(dict(cfg, handoff_dir=str(handoff('onechar', bad_rec))))
    rec('133 handoff receipt digest one char -> bad', st == 'bad' and len(info) == 1 and info[0].startswith('checkpoint_sha256 equals weight digest'), str(info))
    d = handoff('wdiff', good_rec); (d / 'last.pt').write_bytes(w[:-1] + bytes([w[-1] ^ 1]))
    st, info = C.handoff_state(dict(cfg, handoff_dir=str(d)))
    rec('133 handoff weight changed after handoff.json -> bad', st == 'bad' and any(x.startswith('weight on 133') for x in info), str(info)[:200])
    fake_entry = tmp / 'entry.py'; fake_entry.write_text("20261008:'" + '0' * 64 + "'")
    st, info = C.handoff_state(dict(cfg, handoff_dir=str(tmp / 'ok'), entry_path=str(fake_entry)))
    rec('133 entry order digest differs -> bad', st == 'bad' and any(x.startswith('order digest in') for x in info), str(info)[:200])
    rec('133 place writes then accepts identical', C.place(cfg, 'last.pt', w) == 'written' and C.place(cfg, 'last.pt', w) == 'present, identical')
    try:
        C.place(cfg, 'last.pt', w + b'x'); rec('133 place refuses a differing existing file', False)
    except AssertionError:
        rec('133 place refuses a differing existing file', True)
    rec('133 free override', C.free_mib(dict(cfg, free_mib_override=4926)) == 4926)
    import datetime
    t0 = datetime.datetime.fromisoformat('2026-12-13T02:00:00+08:00')
    doc = C.rate_doc((t0, 1000, 4), (t0 + datetime.timedelta(seconds=3600), 37000, 100), real['solo_rows_per_s'], [])
    rec('133 rate_doc five fields, 10 rows/s', sorted(doc) == ['gpu_processes', 'ratio', 'rows_per_s', 'solo_rows_per_s', 'time']
        and doc['rows_per_s'] == 10.0 and doc['solo_rows_per_s'] == 58.963)
    poll = (D.parent / 'n0_entry/records/poll133_08_r2_01.txt').read_text(encoding='utf-8')
    rec('133 gpu_processes parses the 23:25 poll', [p['user'] for p in C.gpu_processes(poll)] == ['thsxw', 'teacup1117', 'teacup1117'])
    rec('133 boundary missing -> None', C.boundary({'ledgers': {'20261008': {'boundary': None}}}, 20261008) is None)
finally:
    shutil.rmtree(tmp)
res.append((True, 'RESULT ' + ('PASS' if all(g for g, _ in res) else 'FAIL')))
body = '\n'.join(x for _, x in res) + '\n'
with open(sys.argv[1], 'x', encoding='utf-8', newline='\n') as f:
    f.write(body)
print(body, end='')
