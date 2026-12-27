"""Seed 07 K7 cause run on GPU1 of 118: loads what cause07.py needs, runs its three passes, prints aggregates only.  No labels.
usage: python -B -u run_cause07.py main|control|report ATTEMPT   (started by run.sh in prod_r1/diag_64k7_s07_a01)
main     stored model in single precision, then the same model in double precision (one process)
control  a fresh process: single precision with the two attention functions of the double pass
report   CPU only: joins the three passes, applies judge_float64_r2.judge, writes SUMMARY.json (stays here), prints EXPORT
A finished step (main.json, control.json, SUMMARY.json) is never run again; a step that stopped before that may be started again
under the next attempt number.  Such a record gets its name only when it is complete, and the report reads only files named in it.
Window names, per-window rows and trajectories stay in this folder (mode 0700): other people's error texts can hold them, so stdout
gives only their type and place, and the full text goes to stderr, a file the read script does not print.
Exit 0 = the step finished; a criterion that does not hold is a result, not an error."""
import hashlib
import json
import os
import subprocess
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
WAIT_TRIES, WAIT_S = 60, 60    # nothing is put on the card while it lacks the increment
SMALL_CLASS = 5                # a batch class with fewer windows is joined to its neighbour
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
FINISHED = {'main': 'main.json', 'control': 'control.json', 'report': 'SUMMARY.json'}
PROGRESS = {}                  # which pass, how many forwards; for the error line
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


def as_json(obj):
    return (json.dumps(obj, sort_keys=True, indent=1) + '\n').encode('utf-8')


def part(stage, attempt, obj):
    """The record of a step, complete and on disk, but not yet under its final name."""
    path = HERE / ('%s.%d.part' % (FINISHED[stage], attempt))
    return path, put(path, as_json(obj))


def finish(stage, path):
    need(not (HERE / FINISHED[stage]).exists(), 'step already finished')
    os.replace(path, HERE / FINISHED[stage])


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


def admission(M):
    """Waits while memory is short or the card reading times out; any other refusal ends the step at once, with the note of card_free."""
    data, notes, inner = JOB.read_bytes(), [], M.L.card_free

    def card_free(*a):
        ok, note = inner(*a)
        notes.append(note)
        return ok, note
    M.L.card_free = card_free
    for i in range(1, WAIT_TRIES + 1):
        notes.clear()
        try:
            job, info = M.K.admit(M.L, data, INCREMENT_MIB, OUTSTANDING_MIB)
            say('card', **info)
            return job
        except subprocess.TimeoutExpired:
            note, wait = 'card reading timed out', True
        except ValueError:
            note = notes[-1] if notes else 'refused before the card was read'
            wait = isinstance(note, dict) and note['free_mib'] - OUTSTANDING_MIB < INCREMENT_MIB
        say('card refused', note=note, reading=i)
        need(wait and i < WAIT_TRIES, 'no admission to the card')
        time.sleep(WAIT_S)


def gpu(stage, attempt, M):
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
    admission(M)
    adapter, flags = M.L.build_adapter(E, job)
    torch.cuda.set_per_process_memory_fraction((INCREMENT_MIB - CONTEXT_MIB) * 2 ** 20 / torch.cuda.get_device_properties(0).total_memory)
    now = json.loads(json.dumps(adapter.identity))
    now.pop('checkpoint_hash_seconds', None)
    then = header['model']
    differ = sorted(k for k in set(now) | set(then) if now.get(k) != then.get(k))
    bad = [k for k in SAME_MODEL if k not in now or k in differ]
    other = {k: [flags.get(k), header['flags'].get(k)] for k in sorted(set(flags) | set(header['flags'])) if flags.get(k) != header['flags'].get(k)}
    say('model', stack=stack, flags=flags, must_be_same=len(SAME_MODEL), fields_that_differ=differ, seconds=round(time.time() - t0, 1))
    need(not bad and not other, 'model or flags differ from the stored ledger: %r %r' % (bad, other))
    calls = count_calls(M.D)
    sel = recorder(M.S, M.K)(adapter.model.motion_decoder, torch)
    rt = NS(adapter=adapter, torch=torch, previous=None, flags=flags, ledger=M.L, entry=E, selections=sel, ops=M.D, inputs=inputs, query_order=sel.query_order)
    done = dict(stage=stage, attempt=attempt, program_sha256=sha(Path(__file__).read_bytes()), stack=stack, flags=flags, tested=len(picked), passes={})
    for variant in VARIANTS[stage]:
        PROGRESS.update(variant=variant, adapter=adapter, before=len(adapter.batch_sizes))
        calls.clear()
        sel.checked = sel.repeated = 0
        torch.cuda.reset_peak_memory_stats()
        t = time.time()
        result = M.K.run_variant(variant, rt, picked)
        name = '%s.%d.npz' % (variant, attempt)
        with open(HERE / name, 'xb') as f:                      # saved as soon as the pass has returned
            np.savez(f, **pack(np, M.K, result))
            f.flush()
            os.fsync(f.fileno())
        done['passes'][variant] = dict(file=name, sha256=M.L.sha_file(HERE / name), seconds=round(time.time() - t, 1), calls=dict(calls), order_checks=sel.checked, order_not_unique=sel.repeated,
                                       peak_allocated_mib=torch.cuda.max_memory_allocated() // 2 ** 20, peak_reserved_mib=torch.cuda.max_memory_reserved() // 2 ** 20)
        say('pass', variant=variant, **{k: v for k, v in done['passes'][variant].items() if k != 'file'})
        need(set(calls) == WANT_CALLS[variant], 'attention functions used: %r' % sorted(calls))
        need(sel.checked == 2 * len(picked) * M.K.LAYERS, 'order checks')
    finish(stage, part(stage, attempt, done)[0])


def classes(by_n):
    """Aggregates by batch length 1, 2 to 127 and 128; a class with few windows is joined to its neighbour.  Single lengths stay in SUMMARY.json."""
    out = []
    for lo, hi in ((1, 1), (2, 127), (128, 128)):
        group = [g for n, g in by_n.items() if lo <= int(n) <= hi]
        if group:
            out.append([lo, hi, joined(group)])
    while len(out) > 1 and min(c['windows'] for _, _, c in out) < SMALL_CLASS:
        i = min(range(len(out)), key=lambda k: out[k][2]['windows'])
        j = min(max(i - 1, 0), len(out) - 2)
        out[j:j + 2] = [[out[j][0], out[j + 1][1], joined([out[j][2], out[j + 1][2]])]]
    return {'%d' % lo if lo == hi else '%d to %d' % (lo, hi): c for lo, hi, c in out}


def joined(groups):
    c = dict(windows=sum(g['windows'] for g in groups), listed=sum(g['listed'] for g in groups), comparisons={})
    for g in groups:
        for name, r in g['comparisons'].items():
            t = c['comparisons'].setdefault(name, dict(max_mm=0.0, changed_windows=0, above_100um=0, above_1mm=0))
            t['max_mm'] = max(t['max_mm'], r['max_mm'])
            for k in ('changed_windows', 'above_100um', 'above_1mm'):
                t[k] += r[k]
    return c


def control_facts(K, picked, runs):
    """Same formula in both precisions: does the gap of the listed windows come back when only the attention functions are replaced?"""
    f = dict(listed=0, listed_again=0, unlisted_above_100um=0, selection_changed_by_functions=0, listed_max_mm_original_functions=0.0, listed_max_mm_replaced_functions=0.0)
    for i, w in enumerate(picked):
        one, old = runs['formula32'][i][1], runs['original32'][i][1]
        before, after = (1000 * K.gap(x['A'][0], x['B'][0]) for x in (old, one))
        above = after > 0.1
        f['listed'] += int(w['listed'])
        if w['listed']:
            f['listed_max_mm_original_functions'] = max(f['listed_max_mm_original_functions'], before)
            f['listed_max_mm_replaced_functions'] = max(f['listed_max_mm_replaced_functions'], after)
        f['listed_again'] += int(w['listed'] and above)
        f['unlisted_above_100um'] += int(above and not w['listed'])
        f['selection_changed_by_functions'] += int(any(K.changes(old[t][1], one[t][1]) for t in 'AB'))
    return f


def control_reading(criteria, f):
    """Written before the run after the plan (r3, attention section); no part of F1-F5.  The replacement functions add in another order,
    so they also round differently: with rounding as the only cause some listed windows may fall below 0.1 mm."""
    if not all(criteria.values()):
        return 'not readable: a criterion does not hold'
    if f['listed_again'] == 0:
        return 'implementation not separated: with the replacement functions alone no listed window is above 0.1 mm'
    if f['listed_again'] < f['listed'] or f['selection_changed_by_functions']:
        return 'implementation not ruled out, which is also possible when only the rounding differs: fewer listed windows above 0.1 mm or another map selection with the replacement functions alone'
    return 'supports precision, no proof of the only cause: every listed window is above 0.1 mm again with the replacement functions in single precision, none in double precision'


def report(attempt, M):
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
    facts = control_facts(M.K, picked, runs)
    reading = control_reading(full['criteria'], facts)
    total = joined(list(by_class.values()))['comparisons']
    export = {k: v for k, v in full.items() if k != 'by_n'}
    export.update(by_batch_class=by_class, all_windows=total, control=facts, control_reading=reading, passes=passes, labels_read=False,
                  order_unique=not any(p['order_not_unique'] for p in passes.values()))
    path, digest = part('report', attempt, dict(export, by_n=full['by_n']))
    for name, ok in full['criteria'].items():
        print('PASS' if ok else 'FAIL', name, flush=True)
    print('FACT windows tested %d, listed %d' % (full['tested'], full['listed']))
    print('FACT single precision: %d windows above 1 mm, %d of them with a changed map selection' % (full['above_1mm'], full['above_1mm_changed']))
    print('FACT single precision: %d windows above 0.1 mm without a changed map selection, largest %.4f mm' % (full['above_100um_unchanged'], full['above_100um_unchanged_max_mm']))
    print('FACT control: %d of %d listed windows above 0.1 mm again, %d other windows above 0.1 mm, map selection changed by the functions alone in %d windows'
          % (facts['listed_again'], facts['listed'], facts['unlisted_above_100um'], facts['selection_changed_by_functions']))
    print('FACT control: largest gap of the listed windows %.4f mm with the original functions, %.4f mm with the replacement functions, both single-precision passes of this run'
          % (facts['listed_max_mm_original_functions'], facts['listed_max_mm_replaced_functions']))
    print('VERDICT', full['historical_rule'])
    print('CONTROL', reading, flush=True)
    print('EXPORT ' + json.dumps(export, sort_keys=True), flush=True)
    say('summary', sha256=digest)
    sys.stdout.flush()
    os.fsync(sys.stdout.fileno())                               # the printed result is on disk before the step counts as finished
    finish('report', path)


def error_line(e):
    """Only the fixed texts of the two need() functions are printed in words; anything else can hold a window name."""
    frames = [(Path(f.filename).name, f.lineno, f.name) for f in traceback.extract_tb(e.__traceback__)]
    own = frames[-1][2] == 'need' and frames[-1][0] in ('run_cause07.py', 'cause07.py')
    line = dict(type=type(e).__name__, at=' > '.join('%s:%d' % f[:2] for f in frames[-4:]), errno=getattr(e, 'errno', None), reason=str(e)[:400] if own else 'text in the .err file')
    if PROGRESS:
        line.update(variant=PROGRESS['variant'], forwards=len(PROGRESS['adapter'].batch_sizes) - PROGRESS['before'])
    return line


def main(v):
    need(len(v) == 2 and v[0] in FINISHED and v[1].isdecimal(), 'step')
    stage, attempt = v[0], int(v[1])
    try:
        need(not (HERE / FINISHED[stage]).exists(), 'step already finished')
        put(HERE / ('%s.%d.start' % (stage, attempt)), as_json(dict(stage=stage, attempt=attempt, pid=os.getpid(), unix=time.time())))
        M = modules()
        report(attempt, M) if stage == 'report' else gpu(stage, attempt, M)
        say('end', stage=stage, attempt=attempt)
        return 0
    except BaseException as e:
        traceback.print_exc()                                   # stderr stays in this folder
        say('error', stage=stage, attempt=attempt, **error_line(e))
        return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
