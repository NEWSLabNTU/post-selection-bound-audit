"""Independent exhaustive SAME-K forward passes, never borrow another model's D."""
from pathlib import Path
import numpy as np
from .common import read, write, require, sha, save_npz, load_npz, digest, commit, verify_commit
from .panel import panel, scene, require_alignment
from .features import axes
from .adapters import create


def generate(c, model):
    p = panel(c)
    require_alignment(c)
    adapter = create(c, model)
    k = adapter.get_K()
    gate = read(Path(c['run_root']) / 'audit' / (model + '_native_sanity.json'))
    require(gate['passed'] and gate['contract'] == p['contract'], 'Run native sanity before gain generation')
    for number, entry in enumerate(p['entries'], 1):
        sid = entry['scene_id']
        s = scene(c, entry, model)
        out = Path(c['run_root']) / 'gains' / model / (sid + '.npz')
        done = out.with_suffix('.json')
        contract = digest([p['contract'], model, sid, sha(c['models'][model]['checkpoint']),
                           sha(Path(c['wf_pools_root'] if model == 'WF' else c['pools_root']) / (sid + '.npz'))])
        if done.exists():
            verify_commit(done, contract)
            continue
        tokens = adapter.get_candidate_pool(s)
        base = adapter.get_native_topk(s)
        j0 = float(adapter.evaluate_subset(s, base)['J'])
        j_repeat = float(adapter.evaluate_subset(s, base)['J'])
        require(abs(j0 - j_repeat) <= c['tolerances']['forward'], 'Nondeterministic baseline')
        outs, ins = axes(len(tokens), k)
        if model == 'SF' and c.get('reuse_verified_SF_gains', False):
            source = Path(c['sf_source']) / 'prepared' / sid / 'gains.npz'
            old = load_npz(source)
            d = np.asarray(old['D'], dtype=np.float64)
            require(d.shape == (k, len(tokens) - k) and np.isfinite(d).all(), 'SF cache action domain changed')
            require(abs(j0 - float(old['J0'])) <= c['tolerances']['gain_replay'], 'SF cached native baseline differs')
            choices = sorted(set([0, len(outs) - 1, int(d.argmax()), int(d.argmin())])) if d.size else []
            replay_error = 0.
            for index in choices:
                selected = tuple(tokens[x] for x in sorted(set(range(k)) - {int(outs[index])} | {int(ins[index])}))
                current_gain = j0 - adapter.evaluate_subset(s, selected)['J']
                replay_error = max(replay_error, abs(current_gain - float(d.ravel()[index])))
            require(replay_error <= c['tolerances']['gain_replay'], 'Verified SF gain cache native replay fails')
            save_npz(out, D=d, J0=old['J0'], Jswap=float(old['J0']) - d,
                     out_tokens=np.asarray(tokens[:k]), in_tokens=np.asarray(tokens[k:]),
                     G1=np.asarray(max(0., float(d.max())) if d.size else 0.))
            commit(done, contract, [out], model=model, scene_id=sid, K=k, independently_generated=True,
                   origin='existing_exact_SF_cache_same_frozen_model', source_gain_sha256=sha(source),
                   recomputed_exhaustively=False, native_replay_max_error=replay_error,
                   checkpoint_sha256=sha(c['models'][model]['checkpoint']))
            print('SF own-cache verified %d/100 %s; %d native swap replays.' % (number, sid, len(choices)), flush=True)
            continue
        partial = out.with_suffix('.checkpoint.npz')
        partial_meta = out.with_suffix('.checkpoint.json')
        j = np.full(len(outs), np.nan, dtype=np.float64)
        if partial_meta.exists():
            r = read(partial_meta)
            require(r['contract'] == contract and r['sha256'] == sha(partial), 'Partial gain cache changed')
            data = load_npz(partial)
            require(data['Jswap'].shape == j.shape and abs(float(data['J0']) - j0) <= c['tolerances']['forward'], 'Partial domain changed')
            j = data['Jswap']
        batch_size = c.get('gain_batch_size', {}).get(model, 1)
        if model == 'WF' and batch_size > 1 and len(outs):
            probe_indices = np.linspace(0, len(outs) - 1, min(batch_size, len(outs)), dtype=int)
            probe_sets = [tuple(tokens[x] for x in sorted(set(range(k)) - {int(outs[index])} | {int(ins[index])}))
                          for index in probe_indices]
            grouped = adapter.evaluate_subsets(s, probe_sets)
            reference = np.asarray([adapter.evaluate_subset(s, selected)['J'] for selected in probe_sets])
            batch_error = float(np.abs(grouped - reference).max())
            if batch_error > c['tolerances']['forward']:
                batch_size = 1
                print('WF batch parity exceeded tolerance; using native singleton calls for ' + sid, flush=True)
        else:
            batch_error = 0.
        completed = int(np.isfinite(j).sum())
        missing = np.flatnonzero(~np.isfinite(j))
        for start in range(0, len(missing), batch_size):
            indices = missing[start:start + batch_size]
            selections = [tuple(tokens[x] for x in sorted(set(range(k)) - {int(outs[index])} | {int(ins[index])}))
                          for index in indices]
            require(all(len(s) == len(set(s)) == k for s in selections), 'Same-K violated')
            j[indices] = adapter.evaluate_subsets(s, selections)
            completed += len(indices)
            if completed // c['gain_checkpoint_actions'] > (completed - len(indices)) // c['gain_checkpoint_actions']:
                save_npz(partial, J0=np.asarray(j0), Jswap=j)
                write(partial_meta, dict(contract=contract, sha256=sha(partial)))
        require(np.isfinite(j).all(), 'Incomplete gains')
        d = (j0 - j).reshape(k, len(tokens) - k)
        save_npz(out, D=d, J0=np.asarray(j0), Jswap=j.reshape(d.shape),
                 out_tokens=np.asarray(tokens[:k]), in_tokens=np.asarray(tokens[k:]),
                 G1=np.asarray(max(0., float(d.max())) if d.size else 0.))
        if model == 'SF':
            old = load_npz(Path(c['sf_source']) / 'prepared' / sid / 'gains.npz')
            require(abs(j0 - float(old['J0'])) <= c['tolerances']['gain_replay']
                    and np.max(np.abs(d - old['D'])) <= c['tolerances']['gain_replay'], 'SF exact gain cache fails historical replay')
        commit(done, contract, [out], model=model, scene_id=sid, K=k, native_sanity_sha256=sha(Path(c['run_root']) / 'audit' / (model + '_native_sanity.json')),
               independently_generated=True, recomputed_exhaustively=True, actual_batch_size=batch_size,
               batch_singleton_max_error=batch_error, checkpoint_sha256=sha(c['models'][model]['checkpoint']))
        print('%s gains %d/100 %s: %d independent swaps' % (model, number, sid, d.size), flush=True)


def verified_gain(c, model, sid):
    path = Path(c['run_root']) / 'gains' / model / (sid + '.npz')
    record = read(path.with_suffix('.json'))
    require(record['model'] == model and record['scene_id'] == sid and record['K'] == c['K'][model]
            and record['checkpoint_sha256'] == c['models'][model]['checkpoint_sha256']
            and record['independently_generated'], 'Gain model identity changed')
    p = panel(c, False)
    pool = Path(c['wf_pools_root'] if model == 'WF' else c['pools_root']) / (sid + '.npz')
    contract = digest([p['contract'], model, sid, c['models'][model]['checkpoint_sha256'], sha(pool)])
    verify_commit(path.with_suffix('.json'), contract)
    return load_npz(path)
