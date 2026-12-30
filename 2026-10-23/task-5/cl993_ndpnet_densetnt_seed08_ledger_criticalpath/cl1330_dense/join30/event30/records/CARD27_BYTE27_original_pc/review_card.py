"""Administrative example-free static inspection of the two proposed scripts. Never execute."""
from pathlib import Path
import ast,re,hashlib
D=Path(__file__).parent
A=Path.cwd()/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'
def check(k,ok):
    print(k,'expected True observed',bool(ok),file=out,flush=True)
    if not ok:raise ValueError(k)
def review():
    key=(D/'records/namespace').read_text('ascii')
    check('private namespace',bool(re.fullmatch('[0-9]{8}T[0-9]{6}',key)))
    root=(A/'dense_subset118/code/subset_job.sh').read_text(encoding='utf-8')
    anchors=[re.search(r'^J=([^;]+);',root,re.M).group(1),re.search(r'^P=(\S+)$',root,re.M).group(1)]
    def parts(x):
        return re.findall(r"directory\([^,]+,'([^']+)'\)",x)
    for i,(name,digest) in enumerate((
        ('CARD27_markers_01.sh','06785d612f6eb7ea9bc71cfe3f5688650e690ee911d8e3917aec230565abab19'),
        ('CARD27_fixed_02.sh','a7a4ebcd4675c5dd9db049ed1e945818323a55d2efc27b9aa9ba9a3b95c28cf4'))):
        raw=(D/name).read_bytes()
        check(name+' bytes',hashlib.sha256(raw).hexdigest()==digest and b'\r' not in raw)
        lines=raw.decode('ascii').splitlines()
        check(name+' no resources',lines[:4]==['nvidia-smi --help >/dev/null 2>&1 || exit 61','set -eu','ulimit -c 0',"exec /usr/bin/python3 -IBS - <<'PC_ONLY'"] and lines[-1]=='PC_ONLY')
        x='\n'.join(lines[4:-1])
        tree=ast.parse(x)
        targets=[ast.unparse(q.func) for q in ast.walk(tree) if isinstance(q,ast.Call)]
        check(name+' directory metadata only', targets.count('os.open')==2 and targets.count('os.stat')==2 and all(v not in targets for v in ('open','exec','eval','os.read','os.listdir','os.walk','os.scandir','os.write','os.system','os.popen','os.fork','os.kill','os.readlink')))
        check(name+' nonfollowing, identity and bounds',all(t in x for t in ('os.O_PATH|os.O_DIRECTORY|os.O_CLOEXEC|os.O_NOFOLLOW','stat.S_ISREG(st.st_mode)','st.st_nlink==1','os.getuid()==1000090','newslab-118-server','signal.alarm(240)','follow_symlinks=False','reversed(chain)')))
        check(name+' exact seeds and markers',all(t in x for t in ("('20261006','20261007','20261008')","'_t%02d'%k) for k in range(96)","'total_'+seed","'FINISHED_288'")))
        check(name+' original directories',all("'"+piece+"'" in x for p in anchors[:1+i] for piece in p.split('/')[1:]))
        if i==0:
            check('baseline has no storage branch',key not in x and '.sqlite' not in x)
            original=raw
        else:
            diff=(D/'records/finals.part.inert').read_bytes().replace(b'@@SESSION@@',key.encode())
            check('one insertion preserves all previous checks',raw.count(diff)==1 and raw.replace(diff,b'')==original)
            check('only final product paths',x.count('.sqlite')==1 and "'"+key+"_a1_'+arm+'.sqlite'" in x and "('N1_0.1','N1b_0.1','N2_0.01','N2_0.1')" in x and '.part' not in x)
    check('no prior receipt for this release in original PC administrative folder',not any(f.name.casefold().startswith('card27') for f in (A/'n0_entry/records').iterdir()))
    print('Static PC only. Device inventory not requested. No command submitted. Existing transport, no parallel requests. Enrollment and current site status untested.',file=out)
with (D/'records/review_card.txt').open('x',encoding='utf8') as out:
    review()
    print('CARD27 candidate pair static pass')