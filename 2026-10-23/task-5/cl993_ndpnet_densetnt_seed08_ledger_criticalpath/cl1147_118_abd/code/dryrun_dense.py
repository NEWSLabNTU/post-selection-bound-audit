"""CL1147 dry run for item D on 118, CPU only: weight 06 through entry r4's own DenseTNT loader (its identity checks), one native
forward of one window, in memory; its coordinates next to the stored 12-11 zero N1 row (a reading). Prints only."""
import argparse, gzip, hashlib, importlib.util, io, json, os, sqlite3, sys
from pathlib import Path
J = Path('/home/thsxw/cl1147_118_abd'); Z = Path('/home/thsxw/dense_n1zero118_20261213'); N = Path('/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1')
CK = Path('/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_20261006/last.pt'); OLD = '/home/thsxw/dense_x118_20261211/run/N1_0.sqlite'
os.environ['N0_MAIN_ENTRY'], os.environ['N0_SOURCES'] = str(Z / 'entry'), str(Z / 'sources')
spec = importlib.util.spec_from_file_location('r4', J / 'code/n0_ledger_r4.py'); n0 = importlib.util.module_from_spec(spec); spec.loader.exec_module(n0)
import numpy as np, torch  # noqa: E401,E402
torch.set_num_threads(1); data = CK.read_bytes(); exp = json.loads((J / 'code/expected.json').read_text()); ok = hashlib.sha256(data).hexdigest() == exp['absolute'][str(CK)]
dense = n0.Dense(argparse.Namespace(), Path(os.environ.get('TMPDIR', '/nonexistent'))); state = torch.load(io.BytesIO(data), map_location='cpu', weights_only=False)
model = dense.load(state, argparse.Namespace(checkpoint=CK, seed=20261006, allow_any_checkpoint=False)).eval()
row = next(r for r in map(json.loads, (N / 'windows.jsonl').read_text().splitlines()) if r['window_id'] == '84100db1b19f7ad0')
raw = gzip.decompress((N / row['payload']).read_bytes()); ok &= hashlib.sha256(raw).hexdigest() == row['payload_sha256']
with torch.inference_mode():
    xy, sc = dense.predict(model, dense.make_input(dense.window(raw, row), row['roster'], {}), 'cpu')
xy, sc = np.asarray(xy, '<f8')[:, :30], np.asarray(sc, '<f8')
top, oxy, osc = sqlite3.connect(f'file:{OLD}?mode=ro&immutable=1', uri=True).execute("SELECT top_index, xy30, scores FROM rows WHERE window_id=? ORDER BY key LIMIT 1", (row['window_id'],)).fetchone()
d = float(np.abs(xy - np.frombuffer(oxy, '<f8').reshape(6, 30, 2)).max()); ok &= xy.shape == (6, 30, 2) and bool(np.isfinite(xy).all() and np.isfinite(sc).all()) and len(osc) == 48
print('DENSE one window on the CPU against the 12-11 card row (a zero N1 row is the native forward): max xy difference m', d, 'first choice equal', int(sc.argmax()) == top, '(reading)')
print('DRYRUN_DENSE', 'PASS' if ok else 'FAIL', flush=True); sys.exit(0 if ok else 1)
