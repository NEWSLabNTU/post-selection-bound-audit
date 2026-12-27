"""P7 noise controls of one seed on WOMD: CL807's producer, version R, over the P5X action cache and the formal ledger.
usage: noise_wf.py PARAMS_JSON PARAMS_SHA256        one attempt per output folder; the segment names the step:
  input_gates   CPU, no model, once for all seeds: P (zero inputs), T (every positive input row against the independent
                reference), U (every vector, in order), K (marked rows through batching and the storage format)
  zero_gates    R (zero N1, every draw, against the ledger's S0 row) and V (zero N2 bit for bit the formal ledger)
  positive      one set: method and amplitude index; needs the seals of both gate steps, made by exactly this code
cl286_forward.py and the cl807_*.py files are unchanged copies.  cl807_gates.py and cl807_gpu.py are not imported (they
pull in the scorer, the 1 TB disk rule and B10): the definitions named below are taken from their pinned bytes.
The ordinal of the noise stream is the position of scenario_id in raw UTF-8 byte order over all windows.
"""
import ast
import hashlib
import json
import multiprocessing
import os
import sys
import time
import traceback
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CL807 = HERE / 'cl807_wayformer_noise_production/code'
sys.path[:0] = [str(HERE), str(CL807)]

import ref_xy30 as R  # noqa: E402
from cl807_artifacts import PREDICTION_FIELDS, Share, decode_predictions, encode_predictions, share_identity  # noqa: E402
from cl807_forward import METHODS, VERSIONS, Draws, Prepared, batch_input_hashes, expanded_maps, invoke, predict_window  # noqa: E402
from cl807_frozen import AMPS  # noqa: E402
from cl807_reference import FIELDS, IndependentWindow, bitwise, verified_fields  # noqa: E402
from wfledger import history as H, ledger as L  # noqa: E402
from wfledger.storage import array_sha, canonical, digest  # noqa: E402

COMMON = {'segment', 'output', 'windows', 'action_cache', 'action_cache_index_sha256', 'min_free_disk_bytes'}
MODEL = {'seed', 'device', 'landing', 'landing_manifest_sha256', 'checkpoint', 'checkpoint_sha256', 'config', 'config_sha256',
         'ledger', 'ledger_seal_sha256', 'input_gates', 'input_gates_seal_sha256'}
NEED = {'input_gates': COMMON | {'workers'}, 'zero_gates': COMMON | MODEL,
        'positive': COMMON | MODEL | {'method', 'amplitude_index', 'zero_gates', 'zero_gates_seal_sha256'}}
PAIRS = [(m, a) for m in METHODS for a in range(len(AMPS[m]))]
ROW_BYTES = {'xy30': 6 * 30 * 2 * 4 + 26, 'full': 6 * 60 * 5 * 4 + 26}
PINNED = {'cl807_gates.py': ('0ae12f788d8f9d0d5065a931a978a11fa32466948808d36ddf09bc1e761db0e4', {'need', 'VectorWitness', 'InputWitness', 'Markers', 'Echo'}),
          'cl807_gpu.py': ('95040b976ce95334e4af002abbb6440702356816bb4bcb5a4a8dfd5a8e0923e1', {'R_LIMIT', 'R_INVESTIGATE', 'r_deltas', 'r_ref_batch', 'r_investigation', 'r_window', 'compare_v_meta'})}


def pinned():
    names = dict(np=np, AGENT_FIELDS=H.AGENT_FIELDS, MAP_FIELDS=H.MAP_FIELDS, METHODS=METHODS, VERSIONS=VERSIONS, bitwise=bitwise,
                 verified_fields=verified_fields, Draws=Draws, Prepared=Prepared, PREDICTION_FIELDS=PREDICTION_FIELDS, invoke=invoke,
                 expanded_maps=expanded_maps, predict_window=predict_window, encode_predictions=encode_predictions,
                 decode_predictions=decode_predictions, build_action=H.build_action)
    for file, (want, wanted) in PINNED.items():
        raw = (CL807 / file).read_bytes()
        R.need(digest(raw) == want, 'CL807 file differs: ' + file)
        nodes = [n for n in ast.parse(raw).body if getattr(n, 'name', None) in wanted
                 or (isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', None) in wanted)]
        R.need(len(nodes) == len(wanted), 'CL807 definitions differ: ' + file)
        exec(compile(ast.Module(body=nodes, type_ignores=[]), file, 'exec'), names)
    return names


G = pinned()


def code_sha():
    return digest(canonical([(f.relative_to(HERE).as_posix(), R.sha_file(f)) for f in sorted(HERE.rglob('*.py'))]))


def cache(p):
    """Index rows in ordinal order; the order itself is checked here."""
    rows = H.load_cache_index(p['action_cache'], p['action_cache_index_sha256'])['windows']
    ids = [r['key']['recording_id'] for r in rows]
    R.need(len(ids) == p['windows'], 'window count differs: %d' % len(ids))
    R.need(ids == sorted(set(ids), key=lambda s: s.encode('utf-8')), 'windows are not in ordinal order')
    return rows, digest(canonical([r['window_id'] for r in rows]))


def sealed(path, want):
    """A sealed folder of this program or of the ledger step: every listed file is read again."""
    raw = (Path(path) / 'SEAL.json').read_bytes()
    R.need(digest(raw) == want, 'seal digest differs: ' + str(path))
    for name, row in json.loads(raw)['files'].items():
        R.need(R.sha_file(Path(path) / name) == row['sha256'], 'sealed file differs: ' + name)
    return Path(path)


def space(out, rows, store, floor):
    status = os.statvfs(str(out))
    R.need(status.f_bavail * status.f_frsize >= floor + int(rows * ROW_BYTES[store] * 1.15), 'free disk below the set size plus the floor')


# ---------------------------------------------------------------- input gates
def input_window(task):
    """P, T, U and K of one window, all ten method and amplitude pairs; version R."""
    folder, row, ordinal = task
    window = H.load_window(folder, row)
    maps, n, inputs = array_sha(window.maps), Counter(), {}
    for method in METHODS:
        zero = IndependentWindow(window, method, 0, ordinal, 0.)
        for batch in Prepared(Draws(window, method, 0, ordinal, zero=True)).batches('formal', 'R'):
            rows = [zero.row(i) for i in range(batch.start, batch.stop)]
            verified_fields(batch.group, {f: np.stack([x[f] for x, _ in rows]) for f in FIELDS}, window.identity + ' P ' + method)
            if method != 'N2':
                verified_fields(batch.group, {f: np.broadcast_to(window.s0[f], (len(rows),) + window.s0[f].shape) for f in FIELDS}, 'P S0')
            R.need(batch.identities == tuple(i for _, i in rows) and list(batch.keys) == zero.keys[batch.start:batch.stop], 'P identities or keys differ')
            n['P_rows'] += len(rows)
        for a in range(len(AMPS[method])):
            draw = Draws(window, method, a, ordinal)
            ref = IndependentWindow(window, method, a, ordinal, draw.amplitude)
            vectors, hashes = G['VectorWitness'](ref), []
            for batch in Prepared(draw, vectors).batches('formal', 'R'):
                rows = [ref.row(i) for i in range(batch.start, batch.stop)]
                R.need(batch.identities == tuple(i for _, i in rows) and list(batch.keys) == ref.keys[batch.start:batch.stop], 'T identities or keys differ')
                seen = G['InputWitness']({f: np.stack([x[f] for x, _ in rows]) for f in FIELDS}, window.maps, '%s T %s a%d' % (window.identity, method, a))
                invoke(seen, batch, validate=False)
                hashes += batch_input_hashes(window, batch, maps)
                n['T_rows'] += seen.rows
            vectors.finish()
            n['U_vectors'] += vectors.count
            R.need(len(hashes) == len(ref.keys), 'T did not cover every row')
            inputs['%s_a%d' % (method, a)] = digest(canonical(hashes))
            # K: rows marked before batching, an echo in place of the model, the share's own writer and reader
            header = share_identity(dict(seed=20261006), method, a, 'R', scope='gate', windows_sha='0' * 64)
            mark, prepared = G['Markers'](header, window, ordinal), Prepared(draw)
            meta, arrays = predict_window(prepared, 'formal', 'R', G['Echo'](), marker=mark)
            if arrays is None:
                R.need(not ref.keys and not mark.count, 'K: an empty set has rows')
                continue
            back = decode_predictions(encode_predictions(header, meta, arrays), header, meta)
            seen = back['trajectory'][:, 0, :20, :2].reshape(len(ref.keys), 40)
            R.need(meta['keys'] == ref.keys and mark.count == len(ref.keys) and [x[1] - x[0] for x in meta['batches']]
                   == [min(128, len(ref.keys) - s) for s in range(0, len(ref.keys), 128)], 'K keys, markers or batches differ')
            want = np.zeros((len(ref.keys), 39), np.float32)
            for q in range(len(ref.keys)):
                want[q, :7] = mark.tag(q)
                if method == 'N2':
                    want[q, 7:] = [mark.pos[x] for x in ref.row(q)[1]]
            R.need(np.array_equal(seen[:, :39 if method == 'N2' else 7], want[:, :39 if method == 'N2' else 7]), 'K markers differ after storage')
            n['K_rows'] += len(ref.keys)
            n['K_tail_batches'] += int(len(ref.keys) % 128 != 0)
    n['windows'] = 1
    n['windows_without_outside_objects'] = int(not window.candidate_ids)
    return dict(ordinal=ordinal, window_id=window.identity, counts=dict(n), input_sha256=inputs)


def input_gates(p, out):
    rows, windows_sha = cache(p)
    tasks = [(p['action_cache'], row, i) for i, row in enumerate(rows)]
    t0, total, last = time.monotonic(), Counter(), time.monotonic()
    with (out / 'WINDOWS.jsonl').open('xb') as handle, multiprocessing.get_context('fork').Pool(p['workers']) as pool:
        for done, got in enumerate(pool.imap(input_window, tasks, chunksize=4), 1):
            total.update(got['counts'])
            handle.write(canonical(got) + b'\n')
            if time.monotonic() - last > 60:
                last = time.monotonic()
                print('%s windows %d of %d, %.0f s' % (R.now(), done, len(tasks), last - t0), flush=True)
        handle.flush()
        os.fsync(handle.fileno())
    R.need(total['windows'] == len(rows), 'a window was not checked')
    return dict(gates=['P', 'T', 'U', 'K'], version='R', windows_sha256=windows_sha, counts=dict(total), seconds=time.monotonic() - t0)


# ---------------------------------------------------------------- model steps
class Progress:
    def __init__(self, inner):
        self.inner, self.identity, self.rows, self.batches = inner, inner.identity, 0, 0
        self.t0 = self.last = time.monotonic()

    def forward(self, fields):
        got = self.inner.forward(fields)
        self.rows, self.batches = self.rows + len(got[2]), self.batches + 1
        if time.monotonic() - self.last > 60:
            self.last = time.monotonic()
            print('%s rows %d, %.1f per second' % (R.now(), self.rows, self.rows / (self.last - self.t0)), flush=True)
        return got


def bound(p):
    """Model, ledger and the sealed input gates, all tied to one another."""
    from wfledger import adapter as A
    rows, windows_sha = cache(p)
    folder = sealed(p['ledger'], p['ledger_seal_sha256'])
    ledger = L.Ledger(folder / 'ledger', R.sha_file(folder / 'ledger/INDEX.json'))
    R.need([w['window_id'] for w in ledger.windows] == [r['window_id'] for r in rows]
           and ledger.header['cache_sha256'] == p['action_cache_index_sha256'], 'ledger and action cache differ')
    gate = sealed(p['input_gates'], p['input_gates_seal_sha256'])
    receipt = json.loads((gate / 'HEADER.json').read_bytes())
    R.need((receipt['segment'], receipt['code_sha256'], receipt['windows_sha256'], receipt['action_cache_index_sha256'])
           == ('input_gates', code_sha(), windows_sha, p['action_cache_index_sha256']), 'the input gates were run on other code or windows')
    files, moved = R.landing(p)
    source = hashlib.sha256(json.dumps({k: v for k, v in moved.items() if k.startswith('source/')}, sort_keys=True).encode()).hexdigest()
    model = A.load_wayformer_checkpoint(R.model_factory(files, moved), files / p['checkpoint'], p['checkpoint_sha256'],
                                        config_sha256=p['config_sha256'], source_sha256=source, device=p['device'])
    R.need(model.identity == ledger.header['model'], 'the model is not the one of the ledger')
    binding = dict(seed=p['seed'], checkpoint_sha256=p['checkpoint_sha256'], formal_sha256=ledger.sha256,
                   cache_sha256=p['action_cache_index_sha256'], code_sha256=code_sha(), input_window_set_sha256=windows_sha)
    return rows, ledger, gate, Progress(model), binding, windows_sha


def zero_gates(p, out):
    rows, ledger, _, model, binding, windows_sha = bound(p)
    space(out, 0, 'xy30', p['min_free_disk_bytes'])
    heads = {m: share_identity(binding, m, 0, 'R', scope='gate', windows_sha=windows_sha, zero=True) for m in ('N1', 'N2')}
    r = dict(rows=0, batches=0, windows=0, max_abs_xy_m=0., max_abs_probability=0., top1_changes=0, windows_investigated=0)
    v, t0 = dict(rows=0, windows=0), time.monotonic()
    with (out / 'WINDOWS.jsonl').open('xb') as handle:
        for ordinal, (row, doc) in enumerate(zip(rows, ledger.windows)):
            window, formal = H.load_window(p['action_cache'], row), ledger.read_predictions(doc)
            line = dict(ordinal=ordinal, window_id=window.identity)
            if window.candidate_ids:
                line['R'] = got = G['r_window'](window, doc, formal, ordinal, model, heads['N1'])
                r.update({k: r[k] + got[k] for k in ('rows', 'batches', 'top1_changes')}, windows=r['windows'] + 1,
                         windows_investigated=r['windows_investigated'] + ('investigation' in got),
                         **{k: max(r[k], got[k]) for k in ('max_abs_xy_m', 'max_abs_probability')})
            meta, arrays = predict_window(Prepared(Draws(window, 'N2', 0, ordinal, zero=True)), 'formal', 'R', model)
            G['compare_v_meta'](meta, doc)
            back = decode_predictions(encode_predictions(heads['N2'], meta, arrays), heads['N2'], meta)
            for name, want in zip(PREDICTION_FIELDS, formal):
                R.need(bitwise(back[name], want), 'V %s: %s differs from the formal ledger' % (window.identity, name))
            v['rows'], v['windows'] = v['rows'] + len(meta['keys']), v['windows'] + 1
            line['V_rows'] = len(meta['keys'])
            handle.write(canonical(line) + b'\n')
        handle.flush()
        os.fsync(handle.fileno())
    R.need(v['windows'] == len(rows) and v['rows'] == sum(len(w['actions']) for w in ledger.windows), 'V did not cover the ledger')
    return dict(gates=['R', 'V'], version='R', windows_sha256=windows_sha, binding=binding, R=r, V=v, forwards=model.rows, seconds=time.monotonic() - t0)


def positive(p, out):
    method, a = p['method'], p['amplitude_index']
    R.need((method, a) in PAIRS, 'not a registered method and amplitude index')
    rows, ledger, gate, model, binding, windows_sha = bound(p)
    zero = json.loads((sealed(p['zero_gates'], p['zero_gates_seal_sha256']) / 'HEADER.json').read_bytes())
    R.need(zero['segment'] == 'zero_gates' and zero['binding'] == binding, 'the zero gates were run on another binding')
    head = share_identity(binding, method, a, 'R', scope='production', windows_sha=windows_sha)
    count = sum(len(w['actions']) if method == 'N2' else (len(w['slot_ids']) - 1) * len(w['candidate_ids']) for w in ledger.windows)
    space(out, count, head['store'], p['min_free_disk_bytes'])
    checked = [json.loads(x) for x in (gate / 'WINDOWS.jsonl').read_bytes().splitlines()]
    share, kept, total, t0 = Share(out / 'share', head, verify_space=False), [], 0, time.monotonic()
    for ordinal, (row, line) in enumerate(zip(rows, checked)):
        R.need((line['ordinal'], line['window_id']) == (ordinal, row['window_id']), 'input gate rows are in another order')
        got, saved = share.produce(Prepared(Draws(H.load_window(p['action_cache'], row), method, a, ordinal)), model)
        R.need(not saved, 'a window was already there')
        if got is not None:                             # produce() has read the shard back from disk
            R.need(digest(canonical(got['meta']['input_sha256'])) == line['input_sha256']['%s_a%d' % (method, a)],
                   'inputs are not those of the input gates: ' + row['window_id'])
            kept.append(row['window_id'])
            total += len(got['meta']['keys'])
    seconds = time.monotonic() - t0
    share.finish(kept)
    R.need(total == count, 'row count differs from the plan')
    return dict(set=dict(method=method, amplitude_index=a, amplitude_m=head['amplitude_m'], version='R'), binding=binding, windows=len(rows),
                windows_with_rows=len(kept), rows=total, seconds=seconds, rows_per_second=total / seconds, share_header_sha256=share.header_sha)


def seal(out):
    """Every file below the folder is listed with its digest in FILES.sha256; SEAL.json binds the list and the top files."""
    names = sorted(f.relative_to(out).as_posix() for f in out.rglob('*') if f.is_file())
    R.write_new(out / 'FILES.sha256', b''.join(('%s  %s\n' % (R.sha_file(out / n), n)).encode() for n in names))
    top = [n for n in names if '/' not in n or n in ('share/HEADER.json', 'share/INDEX.json')] + ['FILES.sha256']
    for n in names + ['FILES.sha256']:
        os.chmod(str(out / n), 0o444)
    R.dump(out / 'SEAL.json', dict(status='sealed', files={n: dict(bytes=(out / n).stat().st_size, sha256=R.sha_file(out / n)) for n in top},
                                   listed_files=len(names), time=R.now()))
    os.chmod(str(out / 'SEAL.json'), 0o444)
    print('SEALED ' + R.sha_file(out / 'SEAL.json'), flush=True)


def main():
    raw = Path(sys.argv[1]).read_bytes()
    R.need(digest(raw) == sys.argv[2], 'parameter file digest differs')
    p = json.loads(raw)
    R.need(p.get('segment') in NEED and set(p) == NEED[p['segment']], 'parameter names differ')
    out = Path(p['output'])
    out.mkdir(parents=True, mode=0o700)
    R.dump(out / 'START.json', dict(pid=os.getpid(), time=R.now(), params=p, params_sha256=sys.argv[2]))
    try:
        info = {'input_gates': input_gates, 'zero_gates': zero_gates, 'positive': positive}[p['segment']](p, out)
        if p['segment'] != 'input_gates':
            import torch
            if p['device'].startswith('cuda'):
                info.update(peak_reserved_bytes=torch.cuda.max_memory_reserved(), peak_allocated_bytes=torch.cuda.max_memory_allocated(),
                            device_name=torch.cuda.get_device_name(0))
        R.dump(out / 'HEADER.json', dict(info, segment=p['segment'], code_sha256=code_sha(), action_cache_index_sha256=p['action_cache_index_sha256'],
                                         params_sha256=sys.argv[2], numpy=np.__version__, finished=R.now()))
        seal(out)
    except BaseException as error:
        R.dump(out / 'FAILED.json', dict(time=R.now(), type=type(error).__name__, message=str(error)[:2000], trace=traceback.format_exc()[-6000:]))
        raise


if __name__ == '__main__':
    main()
