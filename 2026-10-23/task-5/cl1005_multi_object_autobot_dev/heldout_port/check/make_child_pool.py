"""ho_child.py and ho_pool.py from the WOMD v4 files by exact replacements; every old text must occur the stated number of times."""
import sys
src, out = sys.argv[1], sys.argv[2]
def edit(name, new, reps):
    s = open('%s/%s' % (src, name), encoding='utf-8').read()
    for old, rep, n in reps:
        assert s.count(old) == n, (name, s.count(old), old[:70])
        s = s.replace(old, rep)
    open('%s/%s' % (out, new), 'x', encoding='utf-8', newline='\n').write(s)
a = open('%s/wmo_child.py' % src, encoding='utf-8').read()
init = a[a.index('        from cl131.model_adapter import'):a.index("        self.bs = int(cfg['batch_size'])")]
new_init = '''        from cl131.model_adapter import load_checkpoint_model
        import cl1005_core as M
        if tools_sha256() != cfg['tools_sha256']:
            raise RuntimeError('tools_sha256')
        self.CB, self.L, self.M, self.F = CB, L, M, tuple(AGENT_FIELDS)
        self.ad, self.ident = {}, {}
        if sha256_file(cfg['bound_json'][0]) != cfg['bound_json'][1]:
            raise RuntimeError('bound source list digest')
        with open(cfg['bound_json'][0], encoding='utf-8') as f:
            bound = json.load(f)
        for rel, sha in bound.items():
            if sha256_file(Path(cfg['unitraj_root']) / rel) != sha:
                raise RuntimeError('UniTraj source digest %s' % rel)
        for s, c in cfg['seeds'].items():
            ad = load_checkpoint_model(cfg['unitraj_root'], bound, c[0], c[1], cfg['device'], 'highest')
            ad.torch.set_num_threads(1)
            if ad.identity['epoch_completed'] != 100:
                raise RuntimeError('epoch %s' % s)
            self.ad[s] = ad
            self.ident[s] = {k: ad.identity[k] for k in ('checkpoint_sha256', 'epoch_completed', 'matmul_precision', 'device',
                                                         'torch', 'cuda', 'deterministic')}
        with open(os.path.join(cfg['cache'], 'WINDOWS.jsonl'), 'rb') as f:
            raw = f.read()
        import hashlib
        if hashlib.sha256(raw).hexdigest() != cfg['cache_index_sha256']:
            raise RuntimeError('cache index digest')
        self.cache = cfg['cache']
        self.rows = sorted((json.loads(x) for x in raw.decode('utf-8').splitlines() if x.strip()), key=lambda r: r['window_id'].encode('utf-8'))
        if hashlib.sha256('\\n'.join(r['window_id'] for r in self.rows).encode('utf-8')).hexdigest() != cfg['keys_sha256']:
            raise RuntimeError('window order')
'''
edit('wmo_child.py', 'ho_child.py', [
    ('"""Forward child of the WOMD multi-object analysis (dispatch CL1020-29)', '"""Forward child of the held-out multi-object analysis (dispatch CL1183; from wmo_child.py of the WOMD v4 package)', 1),
    ('Runs inside wmo_sandbox.sh (bubblewrap): the converted scenarios, the annotation file, the stand-in truth and every\nrun root are not mounted',
     'Runs inside ho_sandbox.sh (bubblewrap): the label H5, the stand-in labels, the ledgers, the sealed packages and every\nrun root are not mounted', 1),
    ('It knows only: the history-only cache', 'It knows only: the decision-time cache', 1),
    ("'pos': cache position", "'pos': window number in UTF-8 key order", 1),
    ('float32 traj (m, 6, 30, 2) then', 'float32 traj (m, 6, 60, 5) then', 1),
    ("The model entry is the ledger's own: cl131.model_adapter.load_checkpoint_model with the CL250 bindings, then\nforward_cl250_s3.forward_batch (line 62) and its FiniteForward assertion; one batch never mixes windows or seeds.",
     "The model entry is the ledger's own: cl131.model_adapter.load_checkpoint_model, precision 'highest', deterministic; one batch\nnever mixes windows or seeds.", 1),
    (init, new_init, 1),
    ("if meta.get('future_zero') is not True or any('gt' in k or 'future' in k for k in arrays):", "if any('gt' in k or 'future' in k for k in arrays):", 1),
    ("        s0, cand = self.L.window_batches(meta, arrays)\n", "        s0, cand = self.L.window_batches(meta, arrays)\n        if int(np.asarray(arrays['w_track_index_to_predict']).reshape(())) != 0:\n            raise RuntimeError('track index')\n", 1),
    ('tr.append(np.ascontiguousarray(pred[:, :, :30, :2], dtype=np.float32))', 'tr.append(np.ascontiguousarray(pred, dtype=np.float32))', 1),
    ('np.zeros((0, 6, 30, 2), np.float32)', 'np.zeros((0, 6, 60, 5), np.float32)', 1)])
edit('wmo_pool.py', 'ho_pool.py', [
    ('from wmo_child import', 'from ho_child import', 1), ('(dispatch CL1020-29 section 0:', '(as in the WOMD v4 package:', 1),
    ('np.frombuffer(raw, np.float32, m * 360, off).reshape(m, 6, 30, 2); off += m * 360 * 4', 'np.frombuffer(raw, np.float32, m * 1800, off).reshape(m, 6, 60, 5); off += m * 1800 * 4', 1)])
