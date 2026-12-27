"""CL1179 item 1, CPU: for each window the map polygons that have more than 300 others within 200 m, as NDPNet_map_encoder.py:143 asks for them (its other four searches never had more than 32). Reads no label, loads no weight, runs no model.
Usage: cap_count.py eval <part> <parts> <out.jsonl, new>   the 5,858 evaluation windows, same read-only inputs and same entry r4 as CL1147 A
       cap_count.py known                                  the 66 training records of training-00008, whose 14 capped records are known from the search inside the model (record cl1148_diag_07)"""
import argparse, gzip, hashlib, importlib.util, json, os, sys
from pathlib import Path
import torch

torch.set_num_threads(1); RADIUS, CAP = 200.0, 300


def cap(graph):
    p = graph['map_polygon']['position'][:, :2].double(); hit = torch.cdist(p, p) <= RADIUS; hit.fill_diagonal_(False); n = hit.sum(1)
    return dict(polygons=len(p), most=int(n.max()) if len(n) else 0, polygons_over=int((n > CAP).sum()))


if sys.argv[1] == 'known':
    import numpy as np, ctrain_lib as L, forward_train as F
    path = F.Ndp(); z = np.load(L.OUT / 'common/training-00008.npz'); path.open('training-00008')
    got = [i for i in range(len(z['scene'])) if cap(path.item(str(z['scene'][i]), int(z['sdc'][i])))['polygons_over']]; want = [6, 11, 14, 29, 30, 32, 35, 36, 45, 48, 50, 55, 57, 59]
    print('KNOWN', 'PASS' if got == want else 'FAIL', 'observed', got, 'expected', want); sys.exit(got != want)
H, N, J = Path('/home/thsxw/ndp_hours118_20261211'), Path('/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1'), Path('/home/thsxw/cl1147_118_abd')
os.environ['N0_MAIN_ENTRY'], os.environ['N0_SOURCES'] = str(H / 'entry'), str(H / 'sources'); part, parts, out = int(sys.argv[2]), int(sys.argv[3]), Path(sys.argv[4])
spec = importlib.util.spec_from_file_location('r4', J / 'code/n0_ledger_r4.py'); n0 = importlib.util.module_from_spec(spec); spec.loader.exec_module(n0); assert n0.sha(N / 'windows.jsonl') == n0.WINDOWS_SHA
rows = [json.loads(x) for x in (N / 'windows.jsonl').read_text().splitlines()]; assert len(rows) == 5858; work = out.parent / f'part_{part}'; work.mkdir(); ndp = n0.Ndp(argparse.Namespace(), work)
with out.open('x') as f, torch.inference_mode():
    for row in rows[part::parts]:
        raw = gzip.decompress((N / row['payload']).read_bytes()); assert hashlib.sha256(raw).hexdigest() == row['payload_sha256']
        f.write(json.dumps(dict(window_id=row['window_id'], **cap(ndp.make_input(ndp.window(raw, row), row['roster'], {})))) + '\n'); f.flush()
print('PART_DONE', part, 'windows', len(rows[part::parts]))
