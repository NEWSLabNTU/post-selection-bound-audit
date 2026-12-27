nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
set -euo pipefail
# label-free: the registered empty-slot check (T3) of seeds 06 and 07 on GPU1, two processes, one seed after the other
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
cd $G
mkdir t3_r1
cp gate_evidence_mtr.py t3_r1/
cat > t3_r1/t3_mtr.py <<'EOF_F'
"""T3 of the registration (amendment stage 2, B10, dated supplement): does the model read the numbers stored in fully invalid object slots?  Label-free.
Arm A: every native S0 with an empty slot (959 windows, window_id ascending, index 0..958), one input per forward.
Arm B: every single deletion on the 100 speed-list windows (3,100 inputs, list order then slot, index 100000+), the 31 deletions of a window in one forward.
Passes R0, R0' (same input again), P1 all 7.0, P2 the values of the first occupied non-target slot, P3 uniform on [-50, 50) from
Generator(PCG64(SeedSequence([20261113, 143, index]))), written in C order into obj_trajs, then obj_trajs_last_pos, then obj_trajs_pos of the empty slots.
Masks and every other input stay.  Compared bit by bit: 64 trajectories, 64 probabilities, Top-1, the six kept ids and trajectories.
usage: python -B t3_mtr.py run --program P --job J --job-sha S --list T3_LIST.json --under UNDER.json --out DIR --workers W [--limit N]        python -B t3_mtr.py selftest"""
import argparse
import json
import subprocess
import sys
import time
import traceback
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gate_evidence_mtr as G  # noqa: E402

need = G.need
VALUES = ('obj_trajs', 'obj_trajs_last_pos', 'obj_trajs_pos')
PASSES = ('R0', 'R0prime', 'P1', 'P2', 'P3')
OUT = ('traj', 'probs', 'top1', 'kept_ids', 'kept_traj')


def edit(fields, kind, index, slots=None):
    """(changed copy of one input, skipped).  slots None = the fully invalid ones."""
    mask = fields['obj_trajs_mask']
    s = np.flatnonzero(~mask.any(axis=1)).tolist() if slots is None else list(slots)
    need(s and 0 not in s, 'no empty slot, or the target is empty')
    out = {f: v.copy() for f, v in fields.items()}
    if kind == 'P1':
        for f in VALUES:
            out[f][s] = np.float32(7)
    elif kind == 'P2':
        used = [k for k in range(1, G.SLOTS) if mask[k].any()]
        if not used:
            return out, True
        for f in VALUES:
            out[f][s] = fields[f][used[0]]
    else:
        rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261113, 143, index])))
        for f in VALUES:
            v = rng.uniform(-50, 50, size=(len(s),) + fields[f].shape[1:]).astype(np.float32)
            v[v >= np.float32(50)] = np.nextafter(np.float32(50), np.float32(0))
            out[f][s] = v
    keep = [k for k in range(G.SLOTS) if k not in s]
    need(all(np.isfinite(out[f]).all() for f in VALUES), 'nonfinite input')
    need(out['obj_trajs'].tobytes() != fields['obj_trajs'].tobytes(), 'the perturbation changes nothing')
    need(all(out[f][keep].tobytes() == fields[f][keep].tobytes() for f in fields) and out['obj_trajs_mask'].tobytes() == mask.tobytes(), 'something else changed')
    return out, False


def compare(a, b):
    """one input of two passes; both are dicts of arrays without the batch axis"""
    d = np.hypot(*np.moveaxis(a['traj'].astype(float) - b['traj'].astype(float), -1, 0))
    return dict(same=all(a[k].tobytes() == b[k].tobytes() for k in OUT), top1_same=bool(np.array_equal(a['top1'], b['top1'])), max_xy_m=float(d.max()),
                max_probability=float(np.abs(a['probs'].astype(float) - b['probs'].astype(float)).max()), finite=bool(np.isfinite(b['traj']).all() and np.isfinite(b['probs']).all()))


def worker(a):
    P = G.load_program(a.program)
    job = P.load_job(a.job, a.job_sha)
    need(job['kind'] == 'ledger' and job['mode'] == 'real', 'job')
    sys.path.insert(0, job['r4_dir'])
    import entry_tp as E
    import torch
    torch.set_num_threads(1)
    rows = {r['window_id']: r for r in G.lines(job['windows_jsonl'], job['windows_jsonl_sha256'])}
    lst = json.loads(Path(a.list).read_text(encoding='utf-8'))['windows']
    under = json.loads(Path(a.under).read_text(encoding='utf-8'))
    need(under == sorted(set(under)) and set(under) <= set(rows), 'arm A list')
    need(len(under) == 959 and len(lst) == 100, 'registered support: %d and %d' % (len(under), len(lst)))
    tasks = [('A', i, w) for i, w in enumerate(under[:a.limit or None])] + [('B', i, w) for i, w in enumerate(lst[:a.limit or None])]
    adapter, flags = P.build_adapter(E, job)
    result, positive = [], None

    def forward(inputs, arrays, meta):
        o = adapter.forward({f: np.stack([x[f] for x in inputs]) for f in G.FIELDS}, arrays, meta)
        return [{k: np.asarray(o[k][i]) for k in OUT} for i in range(len(inputs))]

    for arm, i, wid in tasks[a.index::a.workers]:
        _, windows = E.load_input(Path(job['inputs_root']) / wid / 'INPUT.json', rows[wid]['input_sha256'])
        (meta, arrays, _), = windows
        s0, cand = ({f: arrays[p + f] for f in G.FIELDS} for p in ('s0_', 'cand_'))
        occ = int(s0['obj_trajs_mask'].any(axis=1).sum()) - 1
        if arm == 'A':
            need(np.flatnonzero(~s0['obj_trajs_mask'].any(axis=1)).tolist() == list(range(1 + occ, G.SLOTS)), 'empty slots are not the tail')
            base, idx, slot = [s0], [i], [-1]
        else:
            need(occ == G.SLOTS - 1, 'a speed-list window is not full')
            dels = [x for x in E.editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])][1:G.SLOTS]
            built = E.editor.build_actions(s0, cand, dels)
            base = [{f: built[f][k] for f in G.FIELDS} for k in range(G.SLOTS - 1)]
            for o, x in enumerate(base, 1):
                want = [k for k in range(G.SLOTS) if k != o]
                need(np.flatnonzero(~x['obj_trajs_mask'].any(axis=1)).tolist() == [G.SLOTS - 1] and all(x[f][:-1].tobytes() == s0[f][want].tobytes() for f in G.FIELDS), 'not the compacted deletion')
            idx, slot = [100000 + i * (G.SLOTS - 1) + k for k in range(G.SLOTS - 1)], list(range(1, G.SLOTS))
        first = forward(base, arrays, meta)
        for p in PASSES[1:]:
            pairs = [(x, False) for x in base] if p == 'R0prime' else [edit(x, p, n) for x, n in zip(base, idx)]
            got = forward([x for x, _ in pairs], arrays, meta)
            for k, (_, skipped) in enumerate(pairs):
                result.append(dict(arm=arm, index=idx[k], window=wid, slot=slot[k], what=p, skipped=skipped, empty=int((~base[k]['obj_trajs_mask'].any(axis=1)).sum()), **compare(first[k], got[k])))
        if arm == 'A' and i == 0:                     # positive control: the same edit in the first occupied slot must change the output
            used = [k for k in range(1, G.SLOTS) if s0['obj_trajs_mask'][k].any()]
            need(used, 'no occupied slot for the positive control')
            positive = compare(first[0], forward([edit(s0, 'P1', 0, [used[0]])[0]], arrays, meta)[0])
    G.new_json(Path(a.out) / ('part_%02d.json' % a.index), dict(rows=result, positive=positive, flags=flags, identity={k: v for k, v in adapter.identity.items() if k != 'checkpoint_hash_seconds'},
               peak_reserved=int(torch.cuda.max_memory_reserved())))
    return 0


def judge(rows, positive, whole):
    table = {}
    for arm in 'AB':
        for p in PASSES[1:]:
            x = [r for r in rows if r['arm'] == arm and r['what'] == p]
            c = [r for r in x if not r['skipped']]
            table[arm + ' ' + p] = dict(inputs=len(x), compared=len(c), skipped=len(x) - len(c), changed=sum(not r['same'] for r in c), top1_changes=sum(not r['top1_same'] for r in c),
                                        max_xy_mm=1000 * max([r['max_xy_m'] for r in c], default=0.0), max_probability=max([r['max_probability'] for r in c], default=0.0), nonfinite=sum(not r['finite'] for r in c))
    repeat = all(table[a + ' R0prime']['changed'] == 0 for a in 'AB')
    support = all(table['A ' + p]['inputs'] == 959 and table['B ' + p]['inputs'] == 3100 for p in PASSES[1:])
    control = positive is not None and not positive['same']
    changed = sum(table[a + ' ' + p]['changed'] for a in 'AB' for p in PASSES[2:])
    status = ('not_attributable' if not repeat else 'fail') if not (whole and support and control and repeat) else ('invariant' if changed == 0 else 'sensitive_to_padding')
    return dict(gate='T3', status=status, table=table, repeat_bitwise=repeat, support_as_registered=support, positive_control_changes=control, positive=positive)


def run(a):
    t0, out = time.time(), Path(a.out)
    out.mkdir()
    cmd = [sys.executable, '-B', str(Path(__file__).resolve()), 'worker'] + sum((['--' + k.replace('_', '-'), str(getattr(a, k))] for k in ('program', 'job', 'job_sha', 'list', 'under', 'out', 'workers', 'limit') if getattr(a, k) is not None), [])
    ps = [subprocess.Popen(cmd + ['--index', str(i)], stdin=subprocess.DEVNULL, stdout=open(out / ('worker_%02d.out' % i), 'wb'), stderr=open(out / ('worker_%02d.err' % i), 'wb')) for i in range(a.workers)]
    rc = [p.wait() for p in ps]
    parts = [json.loads(p.read_text(encoding='utf-8')) for p in sorted(out.glob('part_*.json'))]
    whole = all(c == 0 for c in rc) and len(parts) == a.workers and len({json.dumps(p['identity'], sort_keys=True) for p in parts}) == 1
    rows = sorted((r for p in parts for r in p['rows']), key=lambda r: (r['arm'], r['index'], r['what']))
    doc = judge(rows, next((p['positive'] for p in parts if p['positive']), None), whole)
    doc.update(worker_rc=rc, job_sha256=a.job_sha, list_sha256=G.sha(Path(a.list).read_bytes()), under_sha256=G.sha(Path(a.under).read_bytes()), program_sha256=G.sha(Path(__file__).read_bytes()), seconds=round(time.time() - t0, 1), labels_read=False,
               seed=parts[0]['identity']['seed'] if parts else None, checkpoint_sha256=parts[0]['identity']['checkpoint_sha256'] if parts else None, peak_reserved=[p['peak_reserved'] for p in parts])
    G.new_json(out / 'ROWS.json', rows)
    G.new_json(out / 'SUMMARY.json', dict(doc, rows_sha256=G.sha((out / 'ROWS.json').read_bytes())))
    print('T3', json.dumps(doc, sort_keys=True), flush=True)
    return 0 if doc['status'] in ('invariant', 'sensitive_to_padding') else 3


def selftest():
    rng = np.random.default_rng(1)
    m = np.zeros((32, 21), bool); m[:5] = True
    x = dict(obj_trajs=rng.normal(size=(32, 21, 39)).astype(np.float32), obj_trajs_mask=m, obj_trajs_pos=rng.normal(size=(32, 21, 3)).astype(np.float32), obj_trajs_last_pos=rng.normal(size=(32, 3)).astype(np.float32))
    ok = {}
    for k in ('P1', 'P2', 'P3'):
        y, s = edit(x, k, 3)
        ok[k] = not s and all(y[f][:5].tobytes() == x[f][:5].tobytes() for f in x) and all(y[f][5:].tobytes() != x[f][5:].tobytes() for f in VALUES)
    ok['P2 copies slot 1'] = bool((edit(x, 'P2', 0)[0]['obj_trajs'][7] == x['obj_trajs'][1]).all())
    n = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261113, 143, 3]))).uniform(-50, 50, size=(27, 21, 39)).astype(np.float32)
    ok['P3 is the registered draw'] = edit(x, 'P3', 3)[0]['obj_trajs'][5:].tobytes() == n.tobytes()
    lone = dict(x, obj_trajs_mask=np.vstack([np.ones((1, 21), bool), np.zeros((31, 21), bool)]))
    ok['P2 skipped without an occupied slot'] = edit(lone, 'P2', 0)[1]
    try:
        edit(dict(x, obj_trajs_mask=np.ones((32, 21), bool)), 'P1', 0); ok['full input refused'] = False
    except ValueError:
        ok['full input refused'] = True
    row = lambda arm, i, p, same=True: dict(arm=arm, index=i, what=p, skipped=False, same=same, top1_same=True, max_xy_m=0.0 if same else 0.1, max_probability=0.0, finite=True)
    rows = [row('A', i, p) for i in range(959) for p in PASSES[1:]] + [row('B', i, p) for i in range(3100) for p in PASSES[1:]]
    good, pos = judge(rows, dict(same=False), True), dict(same=False)
    ok['judge invariant'] = good['status'] == 'invariant'
    ok['judge sees one changed input'] = judge(rows[:2] + [row('A', 0, 'P2', False)] + rows[3:], pos, True)['status'] == 'sensitive_to_padding' if rows[2]['what'] == 'P2' else judge([row('A', 0, 'P2', False) if (r['arm'], r['index'], r['what']) == ('A', 0, 'P2') else r for r in rows], pos, True)['status'] == 'sensitive_to_padding'
    ok['judge stops on a changed repeat'] = judge([row('A', 0, 'R0prime', False) if (r['arm'], r['index'], r['what']) == ('A', 0, 'R0prime') else r for r in rows], pos, True)['status'] == 'not_attributable'
    ok['judge fails on a missing input'] = judge(rows[4:], pos, True)['status'] == 'fail'
    ok['judge fails when the positive control does nothing'] = judge(rows, dict(same=True), True)['status'] == 'fail'
    for k, v in ok.items():
        print('PASS' if v else 'FAIL', k)
    print('T3_SELFTEST', 'PASS' if all(ok.values()) else 'FAIL', sum(map(bool, ok.values())), 'of', len(ok))
    return 0 if all(ok.values()) else 3


def main():
    p = argparse.ArgumentParser()
    p.add_argument('what', choices=('run', 'worker', 'selftest'))
    for k in ('program', 'job', 'job-sha', 'list', 'under', 'out'):
        p.add_argument('--' + k)
    for k in ('workers', 'limit', 'index'):
        p.add_argument('--' + k, type=int, default=0)
    a = p.parse_args()
    if a.what == 'worker':
        try:
            return worker(a)
        except Exception:
            traceback.print_exc()
            return 3
    return selftest() if a.what == 'selftest' else run(a)


if __name__ == '__main__':
    sys.exit(main())
EOF_F
cat > t3_r1/T3_LIST.json <<'EOF_F'
{
"source_sha256": "3a290e5b9b2dbb20413ebce8f95c442515db4c54fdc43f1be7e614c8e2f0b30e",
"windows": [
"0151579a47625e587df844ea1b986ace3078e8fdbcd91efce24646eb39fab7e6",
"7eb87ea86ad5973ef1540ceb31759ef0339891a3800417e78240c8dd96a21028",
"96da68b072de3c5a8b4d8a3dc6ec50943406be02b6f8099cd0e90bd2b45d7aff",
"77b6d5334a7181099cebba7d4feb8e57de3d513eddb60e9b2ff560a66551c75c",
"b2a173c337ceeda795fc93cef276169805035259a35e97675da92019507e16f1",
"ec9dbc99083130c931ded7b94c58ae9f1e09ecd9116ef536610466a39a76aa8c",
"66bb38738bda774d115ad825619ae8b7be08b6ed2b50bd664dc4eb0229e5d346",
"9ac5f3e150dd2849bf51d8c7eb3d415948a85fcbb63895a164ba6d6ed8815814",
"45ba36848ecf5aa91932240629da00cd5f63d5385da553ae62e7af8727906ec6",
"564c333c36226013e35e731330faeb08f2abd09500de41aebfbca0de43594072",
"18f3f7892e4032e4ef0661883cdb7b0b911ab05a24cf81521dbe208a47b89341",
"ba80a37cc36a6f1c778d1e378412b250e20c12a55ae980e13eab8979e84946e1",
"662cf3137a670a511fc99e6160b8c2573a17f8266e48d8bf8d1c75292018af57",
"d28a449d7ebbd4e9dbc1de38c80dbd36de397552c67c07a7d8e65bb517a346ee",
"3f966b8e3de8e33641f4b5b471bc6fdb397236cc05b9cd550e31e3784d94f306",
"8d100d6971a8d0aada6e01c212eaa5588657eed0fec7ffb4703c9b6f592eb901",
"a58e83fd6766d0b36fc132147bb99772df2bf619a941e7cea9ecfc9b06b31769",
"e64b81d57329d4bb9c0636c1a7ae47e132e5519014593f3b215101dac156e217",
"f411b9744b8859b9939a3ec6289a290e013dd5ba5c0d097fd8596dba74b698a0",
"31bfce5ddcf8f8e4168d4ddb2177a3f0207f90926ec57105a74b85b4769ae012",
"4077659b056a27c477a0b1455933cc47783f5d27a2cf096cf0c24fa8e1280c97",
"f07e1b36b90a2f6a0aa3ed78916945a7bc200ebd3adb0afac853d4f1456a7298",
"f518a82541139e6099b5e9a927f3b08307524873dba9fc6f9e7ad959f3c540c0",
"2c8139d834202d9b6a20e2113d152ed66c5d3de3481306f2be415ab92e2952f6",
"aee6a204207efdc1e99e847199162b39071af832a93d7643111fb48338c03d7d",
"56fa33f4cdddc5a9ed1e3d637c39574626b9b458621c9445a304597f52b42132",
"02acaadcff37a657d02a3706d4fbde223392ee077a7b7c2a071d341455063140",
"7f51977a87b32ad6c877843f95f795e03bd64cb7289c17642f8b57568541030e",
"f98bf9ef28634cc0708109b6385ddc8bb17d0244e3fe0a4d2ec3f1a7f87739cf",
"256dcbb0789d70c46b87392b6bcb1bb3bae159d86c44d8db1950d51b8dcb7e64",
"5a5d0ef8bc015725fe920764eae40c3425dcf73f38090d89b8ddfa1a61c25a53",
"0b96428cfcb41e870b29a32649bafdba6193a3665e4b090c370e32e85798b138",
"ed6a72da559f53bd0381ac6fa212f46ae9b093416c26c6b8257a14630fc7c04d",
"be9b3dc84520b2810fdb5ee3645cdeeb1416095eecd4e6cd945f15ac98fe6b88",
"dcddd6d87144789542ca5d528fb323a5c55c41023ff78832cc5b6c8a72d5f4ef",
"a692b3943addb140a738954d1e4ed35983baee0a8d415be665fcd276d1793997",
"dbb8dc817277647c970ab73f310d0fbf9f109364fe5e79a443c9f1d58380d344",
"f230e05af7a29117e82f1469e944e5371a92eb1d099cba8506d2fec8896ae94b",
"7bf874062849b027eeca367471e73e6f375406772125af94c10e4598ba149f86",
"828f8fcc0a48c4c90369ea00588a938955f17890ed2462ce51627ec33691341f",
"92b25eb49858082624cb45adafb8820d9acc90b8e3c2a7c908ece4d36946d2dc",
"7ccb0709c8f728877d6f18bb0e7ac737816d3614175cea032e1c131831476ca9",
"8d99feec596ab75ef7492a6c18f09621ed8e5225f5f9b3a60238b78efedd1369",
"52a0910e3b1f88a95adfaef6d8ab6e2a78bfff4c3b38767e2736a4f00272e874",
"6a728857cbe2f7c498228dd8bd53a41244c75f051ab2193b1abdea2393827453",
"263be42735be9c87985aab54fddcb5fda4007a30a556f5126da295dc6bf3923a",
"34f1020fe6f62d8ae6c4b3093d5e6d821c3c8e9e2a3e32b105de85ecf51280ec",
"1cafae34bf7bf400bddfa50c89e6db17de1ccb4e306a69b26e672f24a9ece7b2",
"4a7f51429d381eefabb21e1575922ffed8a567921855508ff9c09066075f0164",
"a9567c37a521bed15cd3b1315c1a492acd924c54b5c67019a69df388eaf556d4",
"0d5ae3b217058e791e4ab2fd434f09f17e8e044f9e354fbf4f2d0165d859df04",
"b6d4c4f7a6551cefbd9dcf556d99c5eb82315d9950654c1715708347a75922c6",
"3c35028ac91d894f7f3423bb1335cb657f9167cfee1a94b19a233ac821f02233",
"4687c41d293534c89b393d3f4c30d6b4652472b1bcd641bf9f2f3fc3acf55b86",
"930a80508cccdcb32b4128861a627199e32c619554ccc6023e4616e7e876a9d8",
"e9164d131f586a1411ba4c27765c949ada29c034e854c15416c8a62a60bfc07b",
"83417a9e1ebb6ed69f12fb5d9f687b15f46a569369de47e184fb925c58ff974a",
"098450b8411f2f400431737397c9b9879e6f2b9edb6d38ebe4563177d7f4dcee",
"3d1e8fc57e26833f2a8acb5a0b7a2ffcf6fc44d588cc0ab8caeea7448fb5ded2",
"e636edfa0f97801d07db6f8140f043abad9a249e67d8c81b50be169691ef2b50",
"0063ba14e06cbce2188751e88c157b71ecf0dbd54cabe498d8b50dc6fcd060a0",
"e04b22a0c528fd34fa01b5aee66f04b73ac19dd47b48c950b6266c0493f13554",
"b6c90ad92d81584263cf05ed38eebea8ee69014da5e764d8f75b21eb87333a57",
"ed3ea7d7c11e688bbb5547eaab4067046e21d91b09813fa86c2fc704e408e5da",
"0acc41857f5e01c2425fd079eeb35f3c78f15304f31a669e6a966bcd40cae128",
"560496a144d7a51280937f2b89fffc0dd7706b58789e17958527105f5f487868",
"69710acaa6cedbf9b9ec91ce635ef15df82f7cae1bef371c125b0cd4abaebac2",
"f0e82a86e2693b7724c57fc047e2aa77c5f9c6ac5296b3a8b9636091d91fc041",
"45eaefe9d2fd8b4f33b223b73f46dcacf1604c4a6793279b1e13b35eccd303e7",
"721fdf1e756905ad1a3d027102e3bf66a5b3d1ae9460a65e32600743c9c2d85f",
"a2ba4b645ae84869caf1ec09cdcee58713e4125978f0ef60e9a64a8a34b12b19",
"c8c1556b2e41ef08ec22accd51553cde65a2ff7caf95608bdce415a6866cc4fe",
"ce5b38905382b36f862d6946d61cda7896e405e844f4d022971a6de5036eb3f9",
"a22283acd7eb2978e8599fe721ab6837979d3128d109e1c683dfc1d64ad18478",
"777875e9075a4a9d7098261daf8eddded536734a9e257404d9826f584413dd7e",
"30e994fbd649710ed33c3e3a92b4328e2bc97c4d0321dc153452f40eaaf9218f",
"79652ff6d1c5146566e756f2917bb158427ebf96d768a3b6e57b0162ec93544b",
"26c7c4941ed3b1ddf64fd35b3820fbe2ff0356cef39c893ff0546bf2cc16c9c1",
"1849cb161ec1d506314e1af20306134c4fcbe1d71eb41fb977bba81686dfc59b",
"442908ce01cdbce41c753c405e6db0072dbb70946627a506ea5bc1c1f651ce63",
"d0560fffa909d30f28ec871b19d2b86c9a24cf0bcb050fa0f30b77ee7329d76f",
"098b2a01cbe8be21228fcd5ad7093db0a752d63b41e4c6ce579d2be6b5633ce2",
"35cc9a387f055ba77b3b755d28212ef72a808f5dadccd422a69a00b5660aa2cc",
"3c3c6c40e3ce5208ab8ae039b225bf3f35f9bcf532f063e054624939638218e1",
"68cab56b59dbad9cc6c02fd9eea8f0eb53fad215b1f89a1ac3e5dd8ec0009c35",
"2ff51a1c2971abe2278ced0cff1dbc6fa6d41a2b8b51262c6aecc57caa86e159",
"a5623e4bb893ec87bff7375fb143a74277189f3f24ebde5598b36e0c58b5d104",
"7c4a12d07fe0c31dd0816b235a49a3d9ac6cefca5c741544ff91219f4c837f2c",
"155819149f6fb40a13bfb1c217a6de60f9aee5a9a11e1b908c0a4d78325ef52a",
"c86bc70056689c5c463e018cc26010501f36a686a3f30d751a23acb348296bfa",
"0a389c77582dd482e660427b36f7494c29f221abc0eb56fe20a9b8e2b768cdf9",
"6776364fe73174a77bbe2c2fe282c14f15f9d51d1ac2e122eadc817dde92fc8e",
"05565b5d54e0f0e7681ba39f4620f236d2acec6feeeea92508deee94434a625d",
"e9aed7703e7c5ed9337ee6cb7fe16e67cd6301cfb8c9cd65a8463b1737c3744a",
"2b5c346e8ad95e72b7bf10d57d115765d9a310e6705759869907a6fd5305a53d",
"65420ca626faf824da83ed3cae55c969d3de40ff05bbc2b14363eba10c24bc82",
"080750cc63ddcfbdcb655329f639689a2d21c0036dee814d8c5b838d93771304",
"aaa620130aa768a407bfc1df221e975da899f81f88d4ce9a5f79868071bbf7c4",
"181183e5e06a5da3dac479e0e82f00d5a85c37e21eccc4b64940a3f012a42e2a",
"bd7d8912d0ca91e37e481e83e5aeb2ed0f264f47aed5c2896adbd14e36f304b8"
]
}
EOF_F
cat > t3_r1/run.sh <<'EOF_R'
set -u
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
E=/home/thsxw/mtr_eval_118_20261212
G=$P/score_gates_r2
PY=/home/thsxw/cl820/cl823/venv/bin/python
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
cd $G/t3_r1
CUDA_VISIBLE_DEVICES= $PY -B t3_mtr.py selftest || { echo SELFTEST_FAILED; exit 3; }
$PY -B - <<'EOF_P' || exit 3
import hashlib, json
L = '/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212/prod_formal_s0%d/LEDGER.jsonl'
W = {'6': 'ed2d0e906540879b453f2f38730cbbe1483909988a154afd9efa12f5cdc57d10', '7': '3041d2afab8b45cd68b08a0a21fe61919736062f63debda9fdc9aed239b28c15'}
got = []
for s in W:
    raw = open(L % int(s), 'rb').read()
    assert hashlib.sha256(raw).hexdigest() == W[s]
    got.append(sorted(r['window_id'] for r in map(json.loads, raw.decode('utf-8').splitlines()) if r['n_actions'] < 32))      # native + one deletion per object, no replacement
assert got[0] == got[1] and len(got[0]) == 959
json.dump(got[0], open('UNDER.json', 'x'))
b = set(json.load(open('../B10_ORDERS.json'))['production']['actions'])
print('ARM_A', len(got[0]), 'speed list equals the windows of the slot-order check', b == set(json.load(open('T3_LIST.json'))['windows']), flush=True)
EOF_P
for s in 06 07; do
  case $s in
    06) PG=$P/tools/ledger_4090_r2.py; PS=6bcf1ea2594c0a972611db50c0c867cec08b0ea86c106f216b936a7f9f43d86e;;
    07) PG=$P/tools/ledger_4090_s07_pc.py; PS=9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79;;
  esac
  echo "$PS  $PG" | sha256sum -c --quiet || { echo "program digest $s"; exit 6; }
  n=0
  until [ "$(nvidia-smi -i $CARD --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 4608 ]; do n=$((n + 1)); [ $n -gt 720 ] && { echo "$(date -Is) no room for $s in 6 h"; exit 4; }; sleep 30; done
  echo "$(date -Is) t3 $s start after $n waits"
  env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=202610$s PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=$CARD PYTHONPATH=$P/tools \
    $PY -B t3_mtr.py run --program $PG --job $G/local_r1/job_s$s.json --job-sha $(cat $G/local_r1/job_s$s.sha) --list T3_LIST.json --under UNDER.json --out s$s --workers 2 > s$s.txt 2> s$s.err
  echo "$(date -Is) t3 $s rc $?"
done
echo T3_END
EOF_R
setsid nohup bash t3_r1/run.sh > t3_r1/run.log 2>&1 < /dev/null &
sleep 40
cat t3_r1/run.log; cat t3_r1/s06/worker_0?.err 2>/dev/null | tail -n 3
echo START_DONE
