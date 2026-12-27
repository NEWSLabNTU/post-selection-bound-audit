"""Seed 07 K7 cause run on GPU1 of 118: loads what cause07.py needs, runs its three passes, prints aggregates only.  No labels.
usage: python -B -u run_cause07.py main|control|report   (cwd and folder: prod_r1/diag_64k7_s07_a01; each step runs once)
main     stored model in single precision, then the same model in double precision (one process)
control  a fresh process: single precision with the two attention functions of the double pass
report   CPU only: joins the three passes, applies judge_float64_r2.judge, writes SUMMARY.json (stays here), prints EXPORT
Window names, per-window rows and trajectories stay in this folder (mode 0700).  Exit 0 = the step finished; a criterion that
does not hold is a result, not an error."""
import hashlib
import json
import os
import sys
import time
import traceback
from collections import Counter
from pathlib import Path
from types import SimpleNamespace as NS

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
PROD = HERE.parent
JOB = PROD / 'jobs' / 'checks_gpu1_s07' / 'gpu1_originals_s07.json'
INCREMENT_MIB = 14336          # signed with the release: one process, all of its memory on the card
CONTEXT_MIB = 1024             # part of the increment kept for the driver context, outside the allocator
OUTSTANDING_MIB = 0            # our other promised jobs on this card; the launch is not allowed otherwise
WAIT_TRIES, WAIT_S = 60, 60    # control only: nothing is started while the card lacks the increment
STACK = ['3.10.12', '2.11.0+cu128', '12.8', 91900]
HEADER_SHA = '684f7a48b6f7d9c6c82f12ce1a9e7dc5b82c07c2fd3253f8d5f77dc57f9fe10e'
LEDGER_SHA = 'a11dae0534312760ef0865e6c1039c93419697653b3307621d289b119591463d'
FILES = {'cause07.py': '8927ef2b4eacdbeff8549f5e945507fe3a838fe56ed86b9d2831e27b76cb8bf9',
         'diag_float64_r3.py': '8708d533e96067e028e30fe2c176446ac9878d09c3d0078254dbfb9b132461f9',
         'diag_map_selection_r2.py': 'd6fc56b9b739b155071afef90df80fbfad6c2cd8949a71fc78f0a5f92b7ec537',
         'judge_float64_r2.py': '85876d5573cf3e6c072c2eaa2804c71422ad450a34b1bbe7be461b380e02302f',
         '../tools/ledger_4090_s07_pc.py': '9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79',
         '../tools/ledger_4090_r2.py': '6bcf1ea2594c0a972611db50c0c867cec08b0ea86c106f216b936a7f9f43d86e',
         '../tools/compare_ledgers.py': '8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d'}
VARIANTS = {'main': ('original32', 'formula64'), 'control': ('formula32',)}
SAME_MODEL = ('seed', 'mode', 'device', 'torch', 'matmul_precision', 'prediction_entry', 'entry_sha256', 'mtr_source_sha256', 'nms_source_sha256', 'checkpoint_sha256',
              'checkpoint_epoch', 'checkpoint_global_step', 'run_id', 'weights_spec_sha256', 'container', 'formal_config_sha256', 'config_sha256', 'a1_eval_config_sha256',
              'intention_points_sha256', 'float32_matmul_precision', 'precision', 'entry_code_sha256', 'required_process_env')


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def say(event, **kw):
    print(json.dumps(dict(event=event, **kw), sort_keys=True), flush=True)


def put(path, data):
    """New file only, on disk before the step goes on."""
    with open(path, 'xb') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    return sha(data)


def put_json(path, obj):
    return put(path, (json.dumps(obj, sort_keys=True, indent=1) + '\n').encode('utf-8'))


def modules():
    for name, want in FILES.items():
        need(sha((HERE / name).read_bytes()) == want, 'file digest ' + name)
    for p in (PROD / 'tools', HERE):
        sys.path.insert(0, str(p))
    import cause07 as K
    import compare_ledgers as C
    import diag_float64_r3 as D
    import diag_map_selection_r2 as S
    import judge_float64_r2 as J
    import ledger_4090_s07_pc as L
    return NS(K=K, C=C, D=D, S=S, J=J, L=L)


def stored(M):
    """The finished originals ledger: header and list by digest, every shard against its listed digest, in list order."""
    job = M.L.load_job(str(JOB), M.K.JOB)
    need(job['kind'] == 'originals' and job['selection'] == 'all' and job['strict'] is False, 'job kind')
    raw = (Path(job['out']) / 'HEADER.json').read_bytes()
    need(sha(raw) == HEADER_SHA, 'stored header digest')
    header, rows = M.C.rows_of(job['out'])
    need(header['ledger_jsonl_sha256'] == LEDGER_SHA and header['job_sha256'] == M.K.JOB, 'stored ledger digest')
    listed = M.L.window_list(job)
    need([r['window_id'] for r in rows] == [r['window_id'] for r in listed], 'stored order')

    def stream():
        for r in rows:
            data, side = M.C.shard(job['out'], r)
            need(set(data) == set(M.K.KEYS), 'stored fields')
            yield side, data

    picked = M.K.select_windows(listed, stream())
    return job, header, picked


def recorder(S, K):
    class Recorder(S.Selections):
        """Selections plus the trajectories each layer selects with, so that the query order is observed and not assumed.
        Decoder source (MTR.py 9860bcbb, bound by the evaluation config): layer 0 selects with the intention points, layer j with
        the output of layer j - 1; axis 1 is the raw query in all of them and in the final output (suppression comes after)."""
        checked = repeated = 0

        def start(self, impose=None):
            super().start(impose)
            self.used = []

        def __call__(self, **kw):
            self.used.append(kw['pred_waypoints'][0].detach().clone())
            return super().__call__(**kw)

        def query_order(self, decoder, sel):
            need(sel is self and decoder.num_decoder_layers == K.LAYERS == len(self.used) == len(self.layers), 'observed layers')
            made = decoder.forward_ret_dict
            need(len(made['pred_list']) == K.LAYERS, 'decoder layers')
            source = [made['intention_points'][0][:, None, 0:2]] + [x[1][0][:, :, 0:2] for x in made['pred_list'][:-1]]
            orders = []
            for given, raw in zip(self.used, source):
                need(given.shape == raw.shape and given.shape[0] == len(K.ORDER), 'waypoint shape')
                hit = (given[:, None] == raw[None]).flatten(2).all(-1)          # row of the selection step x raw query
                need(bool(hit.any(1).all()), 'selection input is not the output of the layer before')
                if bool(hit.diagonal().all()):
                    orders.append(K.ORDER)
                else:
                    orders.append(tuple(hit.int().argmax(1).tolist()))
                self.checked += 1
                self.repeated += int(hit.sum()) != len(K.ORDER)                 # two queries with equal waypoints: order not unique
            return orders
    return Recorder


def count_calls(D):
    """Counts the calls and output types of the two replacement attention functions; the functions themselves are unchanged."""
    calls = Counter()
    for name in ('pair_weight', 'pair_value'):
        def wrapped(*a, _f=getattr(D, name), _n=name):
            out = _f(*a)
            calls['%s %s' % (_n, str(out.dtype).replace('torch.', ''))] += 1
            return out
        setattr(D, name, wrapped)
    return calls


WANT_CALLS = {'original32': set(), 'formula32': {'pair_weight float32', 'pair_value float32'}, 'formula64': {'pair_weight float64', 'pair_value float64'}}


def pack(np, K, result):
    out = {'ids': np.asarray([w for w, _ in result])}
    for i, (_, pair) in enumerate(result):
        for tag in 'AB':
            data, layers, size = pair[tag]
            for k in K.KEYS:
                out['%d_%s_%s' % (i, tag, k)] = data[k]
            out['%d_%s_size' % (i, tag)] = np.asarray(size)
            for j, x in enumerate(layers):
                out['%d_%s_layer%d' % (i, tag, j)] = x
    return out


def unpack(np, K, path):
    with np.load(path, allow_pickle=False) as z:
        return [(str(w), {tag: ({k: z['%d_%s_%s' % (i, tag, k)] for k in K.KEYS}, [z['%d_%s_layer%d' % (i, tag, j)] for j in range(K.LAYERS)], int(z['%d_%s_size' % (i, tag)]))
                          for tag in 'AB'}) for i, w in enumerate(z['ids'])]


def admission(M, tries):
    data = JOB.read_bytes()
    for i in range(tries):
        try:
            job, info = M.K.admit(M.L, data, INCREMENT_MIB, OUTSTANDING_MIB)
            say('card', **info)
            return job
        except ValueError as e:
            if str(e) != 'insufficient or unknown' or i == tries - 1:
                raise
            say('waiting for memory', try_=i + 1)
            time.sleep(WAIT_S)


def gpu(stage, M):
    t0 = time.time()
    job, header, picked = stored(M)
    say('windows', tested=len(picked), listed=sum(w['listed'] for w in picked), seconds=round(time.time() - t0, 1))
    sys.path.insert(0, job['r4_dir'])
    import entry_tp as E
    import torch
    np = E.np
    torch.set_num_threads(1)
    stack = [sys.version.split()[0], torch.__version__, torch.version.cuda, torch.backends.cudnn.version()]
    need(stack == STACK, 'software %r' % stack)
    inputs = {}
    for w in picked:
        (item,) = E.load_input(Path(job['inputs_root']) / w['r']['window_id'] / 'INPUT.json', w['r']['input_sha256'])[1]
        inputs[w['r']['window_id']] = item
    admission(M, WAIT_TRIES if stage == 'control' else 1)
    adapter, flags = M.L.build_adapter(E, job)
    torch.cuda.set_per_process_memory_fraction((INCREMENT_MIB - CONTEXT_MIB) * 2 ** 20 / torch.cuda.get_device_properties(0).total_memory)
    now = json.loads(json.dumps(adapter.identity))
    now.pop('checkpoint_hash_seconds', None)
    bad = [k for k in SAME_MODEL if k not in now or now[k] != header['model'].get(k)]
    need(not bad and flags == header['flags'], 'model or flags differ from the stored ledger: %r' % bad)
    other = sorted(k for k in set(now) | set(header['model']) if now.get(k) != header['model'].get(k))
    say('model', stack=stack, flags=flags, same_fields=len(SAME_MODEL), other_fields_that_differ=other, seconds=round(time.time() - t0, 1))
    calls = count_calls(M.D)
    sel = recorder(M.S, M.K)(adapter.model.motion_decoder, torch)
    rt = NS(adapter=adapter, torch=torch, previous=None, flags=flags, ledger=M.L, entry=E, selections=sel, ops=M.D, inputs=inputs, query_order=sel.query_order)
    done = dict(stage=stage, program_sha256=sha(Path(__file__).read_bytes()), stack=stack, flags=flags, tested=len(picked), passes={})
    for variant in VARIANTS[stage]:
        calls.clear()
        sel.checked = sel.repeated = 0
        torch.cuda.reset_peak_memory_stats()
        t = time.time()
        result = M.K.run_variant(variant, rt, picked)
        name = variant + '.npz'
        with open(HERE / name, 'xb') as f:                      # saved before anything else is checked
            np.savez(f, **pack(np, M.K, result))
            f.flush()
            os.fsync(f.fileno())
        done['passes'][variant] = dict(file=name, sha256=M.L.sha_file(HERE / name), seconds=round(time.time() - t, 1), calls=dict(calls), order_checks=sel.checked, order_not_unique=sel.repeated,
                                       peak_allocated_mib=torch.cuda.max_memory_allocated() // 2 ** 20, peak_reserved_mib=torch.cuda.max_memory_reserved() // 2 ** 20)
        say('pass', variant=variant, **{k: v for k, v in done['passes'][variant].items() if k != 'file'})
        need(set(calls) == WANT_CALLS[variant], 'attention functions used: %r' % sorted(calls))
        need(sel.checked == 2 * len(picked) * M.K.LAYERS, 'order checks')
    put_json(HERE / (stage + '.json'), done)


def classes(by_n):
    """Aggregates by batch class; the length of single windows stays in SUMMARY.json."""
    out = {}
    for n, g in by_n.items():
        n = int(n)
        c = out.setdefault('1' if n == 1 else '2 to 127' if n < 128 else '128', dict(windows=0, listed=0, comparisons={}))
        c['windows'] += g['windows']
        c['listed'] += g['listed']
        for name, r in g['comparisons'].items():
            t = c['comparisons'].setdefault(name, dict(max_mm=0.0, changed_windows=0, above_100um=0, above_1mm=0))
            t['max_mm'] = max(t['max_mm'], r['max_mm'])
            for k in ('changed_windows', 'above_100um', 'above_1mm'):
                t[k] += r[k]
    return out


def control_reading(total):
    """Written before the run; no part of F1-F5.  Same formula in both precisions: does the gap follow the precision?"""
    one, two = total['packing_formula32'], total['packing_formula64']
    if two['above_100um'] or two['changed_windows']:
        return 'not readable: the double pass still differs'
    return 'gap follows the precision' if one['above_100um'] else 'implementation not separated: single precision with the replacement functions shows no gap above 0.1 mm'


def report(M):
    import numpy as np
    _, _, picked = stored(M)
    runs, passes, seen = {}, {}, []
    for stage, variants in VARIANTS.items():
        done = json.loads((HERE / (stage + '.json')).read_text(encoding='utf-8'))
        need(done['stage'] == stage and done['program_sha256'] == sha(Path(__file__).read_bytes()) and tuple(sorted(done['passes'])) == tuple(sorted(variants)), 'step record')
        seen.append((done['stack'], done['flags'], done['tested']))
        for v in variants:
            p = done['passes'][v]
            need(M.L.sha_file(HERE / p['file']) == p['sha256'], 'saved pass digest')
            runs[v] = unpack(np, M.K, HERE / p['file'])
            passes[v] = {k: x for k, x in p.items() if k not in ('file', 'sha256')}
    need(seen[0] == seen[1] and seen[0][2] == len(picked), 'the two processes differ')
    full = M.K.summarize(picked, runs, M.J.judge)
    by_class = classes(full['by_n'])
    total = {}
    for c in by_class.values():
        for name, r in c['comparisons'].items():
            t = total.setdefault(name, dict(max_mm=0.0, changed_windows=0, above_100um=0, above_1mm=0))
            t['max_mm'] = max(t['max_mm'], r['max_mm'])
            for k in ('changed_windows', 'above_100um', 'above_1mm'):
                t[k] += r[k]
    export = {k: v for k, v in full.items() if k != 'by_n'}
    export.update(by_batch_class=by_class, all_windows=total, control_reading=control_reading(total), passes=passes, labels_read=False,
                  order_unique=not any(p['order_not_unique'] for p in passes.values()))
    digest = put_json(HERE / 'SUMMARY.json', dict(export, by_n=full['by_n']))
    for name, ok in full['criteria'].items():
        print('PASS' if ok else 'FAIL', name, flush=True)
    print('VERDICT', full['historical_rule'], flush=True)
    print('EXPORT ' + json.dumps(export, sort_keys=True), flush=True)
    say('summary', sha256=digest)


def main(v):
    need(len(v) == 1 and v[0] in ('main', 'control', 'report'), 'step')
    stage = v[0]
    try:
        put_json(HERE / (stage + '.start'), dict(stage=stage, pid=os.getpid(), unix=time.time()))
        M = modules()
        report(M) if stage == 'report' else gpu(stage, M)
        put_json(HERE / (stage + '.end'), dict(stage=stage, exit=0, unix=time.time()))
        say('end', stage=stage)
        return 0
    except BaseException as e:
        traceback.print_exc()                                   # stderr stays in this folder
        say('error', stage=stage, type=type(e).__name__, reason=str(e)[:300])
        return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
