"""PC stand-in for the cause run over the full comparison.  CPU, invented inputs and weights, no server, no research data.
usage: toy_cause.py ROOT make               prod_r1 (jobs, releases, inputs, both ledgers of 14 invented windows, FULL.json) and FAKE_PY settings
       toy_cause.py ROOT diag CASE ARGS...  the derived program with a stand-in model; CASE plain | weights | leak | residual | crash (stops in its first try)
Real code in the loop: plan_cause, diag_full_s07 / s06, merge_cause, judge_float64_r2, both ledger programs, compare_ledgers, full_compare_r2, entry_tp, editor,
and the MTR decoder methods that toy_site.py (K7 acceptance, draft4) takes from MTR.py.  Invented as there: weights, kernels, inputs, card reading, the rounding fault."""
import hashlib
import io
import json
import shutil
import subprocess
import sys
import types
from pathlib import Path

import numpy as np
import torch

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
X = HERE.parents[1]
E829 = X.parents[1] / 'cl829_mtr_formal_training_entry/exec'
sys.path.insert(0, str(E829 / 'k7_s07_cause_release_20261222/tests'))
import toy_site as T  # noqa: E402

sha = lambda b: hashlib.sha256(b).hexdigest()
SEED = {'s07': 20261007, 's06': 20261006}
CARDS = {'s07': 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8', 's06': 'GPU-24d17003-cd42-7adc-fa80-2da689e6f151'}


def row_reg(self, x):
    """as toy_site.Reg.forward, but the invented rounding fault hits single rows: about one in nine by more than 1 mm with a moved map choice, one in nine by 0.3 mm"""
    dec = self.dec[0]
    y = self.line(x).view(-1, 64, 60, 5) * 0.05
    y = torch.cat([y[..., :2] + dec.intention_points[1].to(y.dtype)[None, :, None], y[..., 2:]], -1)
    if y.shape[0] > 1 and dec.fault and (y.dtype == torch.float32 or dec.case in ('leak', 'residual')):
        big, small = (dec.kind == 0).to(y.device), (dec.kind == 1).to(y.device)
        s = 0.02 if dec.case == 'residual' and y.dtype == torch.float64 else 1.0
        y[big, 13, 4, 0] += .003 * s
        y[small, 13, 4, 0] += .0003 * s
        if self.layer == 2 and s == 1.0:
            y[big, 13, :, 0] += 60.0
    return y.flatten(1).view(len(x), 300)


def swap_top(head, args, out):
    """the same invented fault in the last score head: a few rows get their two highest logits exchanged, some of them moved by more than 1 mm, some not at all"""
    dec = head.dec[0]
    s = out.view(-1, 64)
    if s.shape[0] < 2 or not dec.fault or s.dtype != torch.float32:
        return out
    s = s.clone()
    for j in torch.nonzero(dec.swap).flatten().tolist():
        a, b = s[j].topk(2).indices.tolist()
        s[j, a], s[j, b] = s[j, b].clone(), s[j, a].clone()
    return s.view_as(out)


def dec_forward(self, batch):
    if not hasattr(self.motion_cls_heads[5], 'dec'):
        self.motion_cls_heads[5].dec = [self]
        self.motion_cls_heads[5].register_forward_hook(swap_top)
    x = batch['input_dict']['obj_trajs']
    self.kind = ((x[:, -1, -1, 5].double().abs() * 1000).long() + (x[:, 7, -1, 3].double().abs() * 1000).long()) % 9
    self.swap = (self.kind != 1) & ((x[:, :, -1, 4].double() * 1000).long().sum(1) % 16 == 0)                # whole numbers, so the same row is hit in every packing
    return BASE(self, batch)


BASE = T.Decoder.forward
T.Reg.forward, T.Decoder.forward = row_reg, dec_forward


def adapter(E, seed, case):
    K = types.SimpleNamespace(MODEL={'seed': seed, 'checkpoint_sha256': 'c' * 64})
    torch.manual_seed(0)
    a = T.adapter(E, K, case)
    a.identity['seed'] = seed
    return a


def make(root):
    P = root / 'prod_r1'
    (P / 'tools').mkdir(parents=True)
    for f in ('ledger_4090_r2.py', 'compare_ledgers.py'):
        shutil.copy(T.OLD / f, P / 'tools' / f)
    shutil.copy(T.PC / 'resource07/ledger_4090_s07_pc.py', P / 'tools')
    T.load(root, HERE)
    import entry_tp as E
    import ledger_4090_r2 as L
    inputs, wins, data = root / 'inputs', [], []
    for i in range(14):
        a, nv, nc, meta = T.window((0, 4, 8, 1, 5, 9, 3, 7, 10, 2, 6, 12, 13, 15)[i], 0.002 if i < 9 else 0.0)            # n_actions 1 to 156
        meta.update(window_id='toy-window-%04d' % i, frame=E.FRAME)
        d = inputs / meta['window_id']
        d.mkdir(parents=True)
        np.savez(d / 'history.npz', **a)
        h = sha((d / 'history.npz').read_bytes())
        m = json.dumps({'version': 'mtr-history-membership-1', 'producer': 'toy', 'windows': [{'file': 'history.npz', 'sha256': h, 'meta': meta}]}).encode()
        (d / 'INPUT.json').write_bytes(m)
        wins.append(dict(index=i, window_id=meta['window_id'], input_sha256=sha(m), history_sha256=h, n_slots=nv, n_candidates=nc, all_equal=True))
        data.append((a, meta, h))
    lst = ''.join(json.dumps(w) + '\n' for w in wins).encode()
    (root / 'WINDOWS.jsonl').write_bytes(lst)
    toy = {}
    for tag in SEED:
        ad = adapter(E, SEED[tag], 'plain')
        for packing, size in (('formal', 128), ('certificate', 1)):
            out = root / 'ledgers' / ('prod_%s_%s' % (packing, tag))
            (out / 'w').mkdir(parents=True)
            rows = []
            for a, meta, h in data:
                o, side = E.run_window(ad, meta, a, size)
                side.update(input_sha256=h, seed=SEED[tag], packing=packing)
                buf = io.BytesIO()
                np.savez(buf, side_json=np.frombuffer(E.canonical_json(side).encode('utf-8'), dtype=np.uint8), **o)
                name = 'w/' + E.shard_key(meta['window_id']) + '.npz'
                (out / name).write_bytes(buf.getvalue())
                rows.append({'window_id': meta['window_id'], 'file': name, 'sha256': sha(buf.getvalue()), 'n_actions': len(o['a_type'])})
            lines = ''.join(json.dumps(r, sort_keys=True, separators=(',', ':')) + '\n' for r in rows).encode()
            (out / 'LEDGER.jsonl').write_bytes(lines)
            job = json.loads((E829 / 'eval_4090_production_20261212/jobs/prod_s06_gpu1' / ('prod_%s_s06.json' % packing)).read_bytes())
            job.update(seed=SEED[tag], name='prod_%s_%s' % (packing, tag), checkpoint_sha256='c' * 64, out=str(out), inputs_root=str(inputs), windows_jsonl=str(root / 'WINDOWS.jsonl'), windows_jsonl_sha256=sha(lst), windows_total=14,
                       r4_dir=str(T.TREE / 'label_free_entry/throughput'), tools_dir=str(P / 'tools'), release=str(P / 'release' / ('prod_%s_%s.json' % (packing, tag))), gpu_uuid=CARDS['s07'])
            (P / 'release').mkdir(exist_ok=True)
            (P / 'release' / ('prod_%s_%s.json' % (packing, tag))).write_text(json.dumps({'schema': 'cl829-mtr-ledger-release-v1', 'job_core_sha256': L.core_sha(job), 'seed': SEED[tag], 'release_doc_sha256': 'd' * 64}))
            jd = P / 'jobs' / tag
            jd.mkdir(parents=True, exist_ok=True)
            raw = json.dumps(job).encode()
            (jd / (packing + '.json')).write_bytes(raw)
            toy[tag, packing] = sha(raw)
            head = dict(window_order=[r['window_id'] for r in rows], ledger_jsonl_sha256=sha(lines), job_sha256=sha(raw), model=dict(checkpoint_sha256='c' * 64), flags=T.FLAGS, packing=packing, batch_size=size, order='natural', strict_determinism=False)
            (out / 'HEADER.json').write_text(json.dumps(head))
        card = dict(job, purpose='check', gpu_uuid=CARDS[tag], name='card')
        raw = json.dumps(card).encode()
        (P / 'jobs' / tag / 'card.json').write_bytes(raw)
        toy[tag, 'card'] = sha(raw)
        fc = P / ('full_compare_' + tag)
        fc.mkdir()
        name = fc / ('FULL_formal_vs_certificate_%s.json' % tag)
        r = subprocess.run([sys.executable, '-B', str(X / 'compare_s07/full_compare_r2.py'), str(root / 'ledgers' / ('prod_formal_' + tag)), str(root / 'ledgers' / ('prod_certificate_' + tag)), 'toy', str(name), '2'], capture_output=True, text=True)
        f = json.loads(name.read_text())
        print(tag, 'actions', f['actions'], 'above 1 mm', f['all64_above_1mm'], 'above 0.1 mm', f['all64_above_0.1mm'], 'Top-1 changes', f['top1_changes'], 'rc', r.returncode)
        toy[tag, 'listed'], toy[tag, 'changed'] = f['all64_above_1mm'], f['top1_changes']
    (root / 'TOY.json').write_text(json.dumps({'%s %s' % k: v for k, v in toy.items()}, indent=1))


def diag(root, case, argv):
    prog = Path(argv[0])
    tag = prog.stem[-3:]
    T.load(root, Path.cwd())
    sys.path.insert(0, str(Path.cwd()))
    case_file = Path.cwd() / 'CRASHED'
    if case == 'crash' and 'PART_01' in argv[7] and not case_file.exists():
        case_file.write_text('x')
        print('toy crash')
        return 1
    M = __import__(prog.stem)
    torch.set_num_threads = lambda n: None              # the stand-in model runs on the CPU, where the thread count changes last bits; its ledgers were made with one thread (on 118 the model runs on the card)
    build = lambda E, job: (adapter(E, SEED[tag], 'plain' if case == 'crash' else case), dict(T.FLAGS, card=job['gpu_uuid']))
    M.L.build_adapter = build
    free = lambda job, need: ((Path.cwd() / 'BUSY').exists() is False, 'toy')
    M.L.card_free = free
    if hasattr(M, 'free_memory'):
        M.free_memory = free
    return M.main(argv[1:])


if __name__ == '__main__':
    root = Path(sys.argv[1]).resolve()
    if sys.argv[2] == 'make':
        root.mkdir(parents=True)
        make(root)
    else:
        sys.exit(diag(root, sys.argv[3], sys.argv[4:]))
