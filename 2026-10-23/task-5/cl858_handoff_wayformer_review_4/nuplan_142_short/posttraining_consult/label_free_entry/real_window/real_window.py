"""Checkpoint-independent real-history binding; never manufacture missing MTR fields.

cache: inspect one SHA-bound, complete cache member; write/read three edited inputs.
forward: reuse the accepted writer with a complete MTR INPUT.json and CPU stand-in.
The cache branch does not claim the source roster or a model-boundary observation.
"""
import argparse
import hashlib
import io
import json
from pathlib import Path
import sys
import tarfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'work'))
import entry
import editor
import numpy as np
from cl131.common import AGENT_FIELDS, A_S0, A_DEL, A_REP


def sha(data):
    return hashlib.sha256(data).hexdigest()


def save(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def cache(args):
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=False)
    # Stream to the named member and stop. A partial archive cannot authenticate
    # itself as the complete receipt; authenticate index and this member instead.
    with tarfile.open(args.archive, 'r|') as archive:
        index = None
        for member in archive:
            if Path(member.name).name == 'INDEX.json':
                raw = archive.extractfile(member).read()
                if sha(raw) != args.index_sha256:
                    raise ValueError('index SHA mismatch')
                index = json.loads(raw)
                row, = [r for r in index['windows'] if r['window_id'] == args.window]
                (out / 'SOURCE_INDEX.json').write_bytes(raw)
            elif Path(member.name).name == args.window + '.npz':
                if index is None:
                    raise ValueError('index must precede named member')
                raw = archive.extractfile(member).read()
                if sha(raw) != row['shard_sha256']:
                    raise ValueError('complete member SHA mismatch')
                (out / 'SOURCE.npz').write_bytes(raw)
                break
        else:
            raise ValueError('named member unavailable')
    allowed = {p + f for p in ('s0_', 'cand_') for f in AGENT_FIELDS}
    allowed |= {'map_polylines', 'map_polylines_mask', 'track_index_to_predict'}
    with np.load(io.BytesIO(raw), allow_pickle=False) as z:
        if set(z.files) != allowed:
            raise ValueError('not the bound history-only cache schema')
        arrays = {k: z[k] for k in z.files}
    ids, candidates = row['slot_ids'], row['candidate_ids']
    o, i = ids.index(args.remove), candidates.index(args.insert)
    actions = [(A_S0, -1, -1), (A_DEL, o, -1), (A_REP, o, i)]
    s0, cand = ({f: arrays[p + f] for f in AGENT_FIELDS} for p in ('s0_', 'cand_'))
    built = editor.build_actions(s0, cand, actions)
    records = []
    for j, (kind, slot, candidate) in enumerate(actions):
        post = editor.check_identity(ids, kind, slot, candidates, candidate, row['key']['center_id'])
        records.append(dict(action_key=[int(kind), slot, candidate], post_ids=post,
                            agent_tensor_sha256=editor.tensor_digest(built, j)))
    # Preserve available maps verbatim. This is an edited-input ledger, NOT the
    # accepted prediction ledger, and does not invent missing coordinate fields.
    maps = {k: arrays[k] for k in ('map_polylines', 'map_polylines_mask', 'track_index_to_predict')}
    np.savez(out / 'EDITED_INPUTS.npz', **built, **{'fixed_' + k: v for k, v in maps.items()})
    save(out / 'ACTIONS.json', records)
    persisted = json.loads((out / 'ACTIONS.json').read_text(encoding='utf-8'))
    wanted = [int(A_REP), o, i]
    j, = [j for j, r in enumerate(persisted) if r['action_key'] == wanted]
    checks = {}
    with np.load(out / 'EDITED_INPUTS.npz', allow_pickle=False) as z:
        back = {f: z[f] for f in AGENT_FIELDS}
        for f in AGENT_FIELDS:
            expected = np.concatenate((s0[f][:o], s0[f][o + 1:], cand[f][i:i + 1]), axis=0)
            checks[f] = dict(candidate_tail=editor.arrays_equal(back[f][j, -1], cand[f][i]),
                             full_replacement=editor.arrays_equal(back[f][j], expected),
                             native=editor.arrays_equal(back[f][0], s0[f]),
                             deletion=editor.arrays_equal(back[f][1], np.concatenate((s0[f][:o], s0[f][o + 1:], np.zeros_like(s0[f][:1])), axis=0)),
                             target=all(editor.arrays_equal(back[f][k, 0], s0[f][0]) for k in range(3)))
        if not all(all(c.values()) for c in checks.values()):
            raise ValueError('source-to-edited-input readback mismatch')
        if not all(editor.arrays_equal(z['fixed_' + k], v) for k, v in maps.items()):
            raise ValueError('fixed map changed')
        if editor.tensor_digest(back, j) != persisted[j]['agent_tensor_sha256']:
            raise ValueError('persisted action digest mismatch')
        # Single-field negative: wrong candidate's history under the same ID.
        wrong = {f: v.copy() for f, v in back.items()}
        wrong['obj_trajs'][j, -1] = cand['obj_trajs'][(i + 1) % len(candidates)]
        wrong_row_rejected = not editor.arrays_equal(wrong['obj_trajs'][j, -1], cand['obj_trajs'][i])
        if not wrong_row_rejected:
            raise ValueError('chosen negative does not discriminate the two candidates')
    missing = sorted(entry.INPUT_FIELDS - set(arrays) - {'w_' + k for k in maps})
    result = dict(status='PARTIAL_REAL_HISTORY_READBACK; MTR_FORWARD_BLOCKED', invocation=sys.argv,
                  key=row['key'], window_id=args.window, index_sha256=args.index_sha256,
                  source_shard_sha256=row['shard_sha256'], cache_bindings=index['bindings'],
                  archive_bytes=Path(args.archive).stat().st_size, whole_archive_verified=False,
                  slot_ids=ids, candidate_ids=candidates, removed_id=args.remove, inserted_id=args.insert,
                  replacement_action_key=wanted, replacement=records[j], fields=checks,
                  edited_inputs_sha256=sha((out / 'EDITED_INPUTS.npz').read_bytes()),
                  candidate_source_row=i, inserted_slot=31, fixed_maps_equal=True,
                  negative_wrong_history_rejected=wrong_row_rejected,
                  missing_input_fields=missing, prefilter_source_roster_available=False,
                  native_MTR_producer_verified=False, actual_model_boundary_observed=False,
                  prediction_ledger_written=False, real_MTR_forward=False, labels_read=False)
    save(out / 'READBACK.json', result)
    print(json.dumps(result, indent=2))


class Capture:
    """Observe actual arguments entering the accepted adapter, without altering them."""
    def __init__(self, adapter, directory):
        self.adapter, self.identity = adapter, adapter.identity
        self.directory = directory
        self.rows = []

    def forward(self, built, arrays, meta):
        n = len(built['obj_trajs'])
        for j in range(n):
            number = len(self.rows)
            file = '%06d.npz' % number
            np.savez(self.directory / file, **{f: built[f][j] for f in AGENT_FIELDS})
            self.rows.append(dict(window_id=meta['window_id'], file=file,
                                  tensor_sha256=editor.tensor_digest(built, j)))
        return self.adapter.forward(built, arrays, meta)


def forward(args):
    # This branch requires a complete independently produced MTR input. It does
    # not convert the Wayformer cache or establish missing upstream provenance.
    _, windows = entry.load_input(args.input, args.input_sha256)
    if len(windows) != 1:
        raise ValueError('one-window scope')
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=False)
    boundary = out / 'boundary'
    boundary.mkdir()
    adapter = Capture(entry.make_adapter(entry.ROOT, 'synthetic', 20261007), boundary)
    result = entry.write_ledger(args.input, args.input_sha256, out / 'prediction', adapter, 'formal')
    row, = [json.loads(s) for s in (out / 'prediction/LEDGER.jsonl').read_text().splitlines()]
    pred, side = entry.upstream_ledger.load_shard(str(out / 'prediction'), row)
    keys = entry.prediction_view(pred, side)['action_keys']
    if len(adapter.rows) != len(keys):
        raise ValueError('boundary action count mismatch')
    for j, capture in enumerate(adapter.rows):
        with np.load(boundary / capture['file'], allow_pickle=False) as z:
            digest = editor.tensor_digest({f: z[f] for f in AGENT_FIELDS})
        if digest != side['tensor_sha256'][j] or digest != capture['tensor_sha256']:
            raise ValueError('model-boundary and prediction-ledger digest mismatch')
        capture['action_key'] = keys[j]
    save(out / 'BOUNDARY.json', adapter.rows)
    save(out / 'READBACK.json', result)
    print(json.dumps(result, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest='command', required=True)
    p = subs.add_parser('cache')
    for name in ('archive', 'index-sha256', 'window', 'remove', 'insert', 'out'):
        p.add_argument('--' + name, required=True)
    p = subs.add_parser('forward')
    for name in ('input', 'input-sha256', 'out'):
        p.add_argument('--' + name, required=True)
    args = parser.parse_args()
    {'cache': cache, 'forward': forward}[args.command](args)


if __name__ == '__main__':
    main()
