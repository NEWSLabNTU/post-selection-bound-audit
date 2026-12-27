from pathlib import Path
import difflib, hashlib
p=Path(__file__).resolve().parent
a=p/'d2_dayseries.py'
assert hashlib.sha256(a.read_bytes()).hexdigest()=='3fe15465844e607280484c9a1c412cd46984a333a8cdc69d30c0c404812d96ea'
old=a.read_text(encoding='utf8')
new=old
def sub(x,y):
    global new
    assert new.count(x)==1,x
    new=new.replace(x,y)
sub('from wf_rehearsal_input import prepare','from d2_b_entry import setup, check_loaded, mark_preopen')
sub("ap.add_argument('--fixture-root', required=True)", """ap.add_argument('--fixture-root')
    ap.add_argument('--mode', choices=('pc','host-synthetic','formal'), required=True)
    ap.add_argument('--config', required=True)
    ap.add_argument('--config-sha', required=True)
    ap.add_argument('--authority')
    ap.add_argument('--authority-sha')
    ap.add_argument('--access-snapshot')
    ap.add_argument('--unlock')""")
sub("a.delta, lock_sha = prepare(a)\n    a.unlock = ''","a.delta, lock_sha, bound = setup(a)")
sub("    if os.environ.get('CL162_REAL_LABEL_UNLOCK'):\n        return stop(2, 'CL162_REAL_LABEL_UNLOCK is set in the environment; the unlock is passed only by --unlock')\n","")
sub("    rec['module_sha256'] = mod_sha","    check_loaded(bound, mod_sha)\n    rec['module_sha256'] = mod_sha")
sub("    # ---- the one label access\n    t0 = time.time()\n    lab = LB.open_label_table(a.labels, a.features, real_unlock=(a.unlock or None))","""    try:
        ref = CMP.reference_points(load_json(a.reference))
        if len(ref) != 16 or not all(math.isfinite(v) for v in ref.values()):
            raise ValueError('reference has a non-finite or incomplete point set')
        SI = RP.load_stat_inference(a.stat_inference)
    except (ValueError, KeyError, TypeError, OSError) as exc:
        return stop(2, 'pre-open reference/stats: ' + str(exc))
    mark_preopen(a, 'wayformer_d2_b')
    rec['pre_open'] = now()
    wjson(os.path.join(a.out, 'run_record.json'), rec)
    # ---- the one label access
    t0 = time.time()
    try:
        lab = LB.open_label_table(a.labels, a.features, real_unlock=(a.unlock or None))
    except Exception as exc:
        return stop(2, 'label boundary failed: ' + type(exc).__name__ + ': ' + str(exc))""")
sub("    SI = RP.load_stat_inference(a.stat_inference)\n    rep =","    rep =")
sub("    ref = CMP.reference_points(load_json(a.reference))\n    ok, rows", "    ok, rows")
b=p/'d2_dayseries_b.py'
with b.open('xb') as f:f.write(new.encode('utf8'))
with (p/'DIFF_CL1039_D2A_TO_D2B.diff').open('xb') as f:
    f.write(''.join(difflib.unified_diff(old.splitlines(keepends=True),new.splitlines(keepends=True),fromfile=a.name,tofile=b.name)).encode('utf8'))
