from pathlib import Path
import hashlib, json, shutil, tarfile

here=Path(__file__).resolve().parent
t5=here.parents[2]
mtr=t5/'cl829_mtr_formal_training_entry/exec/mtr_blindfit_20261212/r3/code'
base=t5/'cl449_heldout_blind_fit_entry/deploy'
wf=t5/'cl471_wayformer_training/cl787_stage_a'
out=here/'blindfit_wf_a01'

def sha(b): return hashlib.sha256(b).hexdigest()

def manifest(p):
    return {n:h for h,n in (line.split(maxsplit=1) for line in p.read_text().splitlines())}

mtr_manifest=manifest(mtr.parent/'SHA256SUMS.txt')
base_manifest=manifest(base/'SHA256SUMS_deploy_v5.txt')
wf_manifest=manifest(wf/'SHA256SUMS_CODE.txt')
updated={
'cl449/codefiles.py','cl449/inputs.py','cl449/realbind.py','cl449/receipt.py','cl449/supervisor.py',
'cl449/truth.py','cl449/worker.py','frozen/cl162v12/cl162/core.py','frozen/cl162v12/cl162/features_v1.py',
'frozen/cl259/cl240_core.py','launch/blindfit_launch.sh'
}
reader=('__init__.py','adapter.py','history.py','ledger.py','storage.py')
def get_mtr(n):
    p=mtr/n
    b=p.read_bytes()
    candidates=[mtr_manifest.get(k) for k in (n, 'code/'+n, './code/'+n)]
    if sha(b) not in candidates: raise ValueError((n,sha(b),candidates))
    return b
files={}
with tarfile.open(base/'deploy_cl449_v5.tar') as tar:
    for n,h in base_manifest.items():
        if n.startswith('tests/'): continue
        b=tar.extractfile(n).read()
        if sha(b)!=h: raise ValueError(('baseline',n,sha(b),h))
        files[n]=get_mtr(n) if n in updated else b
for n in reader:
    b=(wf/'wfledger'/n).read_bytes()
    if sha(b)!=wf_manifest['wfledger/'+n]: raise ValueError(('reader',n,sha(b)))
    files['frozen/wfledger/wfledger/'+n]=b

def patch(n, old, new, count=1):
    b=files[n]
    x,y=old.encode(),new.encode()
    if b.count(x)!=count: raise ValueError((n,old,b.count(x),count))
    files[n]=b.replace(x,y)

n='cl449/inputs.py'
a=files[n].decode()
start=a.index('def s0_summary(')
stop=a.index('# ================================================================================================ the label-free stage',start)
patch(n,a[start:stop],'''def s0_summary(traj, probs):
    """Frozen Wayformer nuPlan plan L308-309: native six-mode storage order."""
    p = np.asarray(probs, dtype=np.float64)
    t = np.asarray(traj, dtype=np.float64)[:, :30, :2]
    need(p.shape == (6,) and t.shape == (6, 30, 2))
    ordered = np.sort(p)[::-1]
    top = t[int(np.argmax(p))]
    return np.concatenate([p, [ordered[0] - ordered[1]], top[list(Q.FRAMES_123)].reshape(-1), t[:, 29, :].std(axis=0)])


''')
patch(n,"        check_file(inp['input_list'], inp['input_list_sha256'])","        check_file(inp['eval_window_list'], inp['eval_window_list_sha256'])\n        need(os.path.realpath(inp['eval_window_list']) == os.path.realpath(os.path.join(fd, 'eval_windows.csv')))")
a=files[n].decode()
start=a.index("        need(lh['packing']")
stop=a.index('        self.ledger_header',start)
patch(n,a[start:stop],'''        need(lh['packing'] == 'formal' and int(lh['batch_size']) == int(inp['ledger_batch_size'])
             and lh['cache_sha256'] == inp['cache_index_sha256']
             and lh['model'] == inp['ledger_model']
             and lh['model']['checkpoint_sha256'] == inp['checkpoint_sha256']
             and lh['model']['model'] == 'Wayformer' and lh['model']['epoch'] == 150
             and lh['model']['precision'] == 'float32/highest' and lh['model']['deterministic'] is True)
''')
patch(n,'s0_summary(traj[0], probs[0], prediction.kept[0])','s0_summary(traj[0], probs[0])')
patch(n,'one MTR system','one Wayformer system')
patch(n,'and the MTR input list','and the bound evaluation window list')
for n in ('cl449/receipt.py','cl449/worker.py'):
    patch(n,'cl829-mtr-blindfit-1.0','cl1025-wf-blindfit-1.0')
for n in ('cl449/receipt.py','cl449/supervisor.py','cl449/worker.py'):
    patch(n, "'input_list'", "'eval_window_list'")
    if n!='cl449/receipt.py': patch(n,"'input_list_sha256'","'eval_window_list_sha256'")
patch('cl449/codefiles.py',"'frozen/wfledger/wfledger/__init__.py', 'frozen/wfledger/wfledger/history.py',","'frozen/wfledger/wfledger/__init__.py', 'frozen/wfledger/wfledger/adapter.py', 'frozen/wfledger/wfledger/history.py',")
# Intentionally unbound real identity; this dispatch never creates a real label path or release.
a=files['cl449/realbind.py'].decode()
patch('cl449/realbind.py', "Fixed identities of the real MTR nuPlan blind fit.", "CL1025 Wayformer blind fit: formal identity deliberately unbound.")
patch('cl449/realbind.py', "'/home/thsxw/cl829_mtr_policy/blindfit_real/s%d'", "'/home/thsxw/cl788/wayformer_nuplan_postfit_cl1025/blindfit_real/s%d'")
for k in ('input_list_sha256','H5_SHA256'):
    line=next(l for l in files['cl449/realbind.py'].decode().splitlines() if l.strip().startswith(repr(k)+':') or l.startswith(k+' ='))
    patch('cl449/realbind.py',line,("    'eval_window_list_sha256': None," if k.startswith('input') else "H5_SHA256 = None"))
# GNU time reaps the original supervisor and worker. It writes only an observational file.
patch('launch/blindfit_launch.sh','ionice -c2 -n7 "$PY"', 'ionice -c2 -n7 /usr/bin/time -f "WALL_S=%e\\nMAX_RSS_KIB=%M\\nEXIT=%x" -o "$RUN_ROOT/$LAUNCH_ID.time" "$PY"')

n='tests/standin_data.py'
files[n]=get_mtr(n)
patch(n,'real MTR file formats','Wayformer file formats')
patch(n,'64 queries','six stored modes')
patch(n,'QUERIES, KEPT = 31, 32, 64, 6','QUERIES = 31, 32, 6')
patch(n,'from wfledger.ledger import action_rows, batch_slices','from wfledger.ledger import batch_slices\n    def action_rows(slots, candidates):\n        return [dict(kind=a.kind, slot=a.slot, candidate=a.candidate,\n                     object_id=slots[a.slot] if a.slot>=0 else None,\n                     candidate_id=candidates[a.candidate] if a.candidate>=0 else None)\n                for a in actions_for(slots,candidates)]')
patch(n,"        idir = os.path.join(ldir, 'index')\n        os.makedirs(os.path.join(ldir, 'w'), exist_ok=True)\n        os.makedirs(idir, exist_ok=True)","        idir = ldir\n        os.makedirs(idir)")
patch(n,'            kept = np.empty((n, KEPT), dtype=np.int64)\n','')
start=files[n].decode().index('                top = int(np.argmax(prob[j]))')
stop=files[n].decode().index('            buf = io.BytesIO()',start)
patch(n,files[n].decode()[start:stop],'''            full = np.zeros((n, QUERIES, 60, 5), dtype=np.float32)
            full[:, :, :30, :2] = traj
            arr = dict(trajectory=full, probability=prob, top1=np.argmax(prob, axis=1).astype(np.int16))
''')
patch(n,"'w/%s.npz' % r['window_id'][:24]", "'%s.npz' % r['window_id']")
patch(n,"'file': name, 'shard_sha256': sha_bytes(data)","'shard_sha256': sha_bytes(data)")
a=files[n].decode()
start=a.index("        run = 'synthetic-mtr")
stop=a.index('        hsha =',start)
patch(n,a[start:stop],'''        run = 'synthetic-wf-%d' % s
        model = {'model':'Wayformer','epoch':150,'precision':'float32/highest','deterministic':True,
                 'checkpoint_sha256':sha_bytes(run.encode())}
        head = {'schema':'cl787-ledger-v1','packing':'formal','batch_size':128,'K':K,'slots':SLOTS,
                'store':'full','cache_sha256':csha,'model':model}
''')
a=files[n].decode()
patch(n,"'input_list': info['input_list'],\n                       'input_list_sha256': sha_file(info['input_list'])","'eval_window_list': os.path.join(fdir, 'eval_windows.csv'),\n                       'eval_window_list_sha256': files['eval_windows.csv']")
patch(n,"'run_id': run, 'checkpoint_sha256': sha_bytes(run.encode())","'run_id': run, 'checkpoint_sha256': sha_bytes(run.encode()),\n                       'ledger_model': json.loads(open(os.path.join(ldir,'HEADER.json'),encoding='utf-8').read())['model']")
# Guard the conversion script itself: no declared change can be hidden, and no unchanged byte may drift.
diff = {n for n,b in files.items() if n in base_manifest and not n.startswith('tests/') and sha(b)!=base_manifest[n]}
if diff!=updated: raise ValueError(('unexpected baseline differences',sorted(diff^updated)))
out.mkdir()
for n,b in files.items():
    p=out/n
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_bytes(b)
identity={n:sha(b) for n,b in sorted(files.items())}
(here/'CL1025_B_CODE_SHA256.json').write_text(json.dumps(identity,indent=2)+'\n')
print('B-1 versions:',len(identity),'files;',len(diff),'authorized runtime differences;',len(base_manifest.keys()&files.keys()-diff-{'tests/standin_data.py'}),'unchanged deployed files')
for n in sorted(diff): print('DIFF',n,base_manifest[n],identity[n])
