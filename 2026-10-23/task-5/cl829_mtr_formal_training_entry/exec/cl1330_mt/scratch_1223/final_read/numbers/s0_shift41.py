"""How far S0 of the certificate C lies from S0 of the main ledger F, one seed. No label, no order ledger, no stage list, no receipt.
Per window the mean over the thirty frames of the distance between the two S0 forecasts; printed: count, mean, median and largest over the windows,
in mm. No window name, no single window.
S0 is row 0 of a shard (action (0, -1, -1), the unchanged input); its forecast is the path traj[0, top1[0]], top1 being the largest probability;
stored in metres in the frame native_center_local_xy. Every shard goes through downstream.read_shard, as in ledger41.Source.window.
Usage: s0_shift41.py <code folder> <document with inputs and ledgers, in the shape of a release> <its sha256> <seed> <windows> [generated.json]
Needed from the document: mode (made-up in a rehearsal, whose ledgers do not name their unit), inputs.input, inputs.selection,
ledgers.<seed>.checkpoint_sha256, ledgers.<seed>.F and .C with root and the pins of HEADER.json and LEDGER.jsonl. About 110 GB are read per real
seed: the digest of a shard needs the whole file. The last argument is for a rehearsal."""
import hashlib
import json
import math
import sys
from pathlib import Path

CODE = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(CODE))
import numpy as np

import downstream
import ledger41
import measure41
from store41 import need


def main(document, pin, seed, windows, generated=None):
    data = Path(document).read_bytes()
    need(hashlib.sha256(data).hexdigest() == pin, 'document_digest')
    d, files = json.loads(data), ledger41.Files()
    if generated:
        sys.path.insert(0, str(CODE.parent / 'rehearsal'))
        import generated41
        files = generated41.Generated(**json.loads(Path(generated).read_bytes()))
    get = lambda x: files.get(x['path'], x['sha256'])
    items, chosen = (json.loads(get(d['inputs'][k]))['windows'] for k in ('input', 'selection'))
    ids = [x['meta']['window_id'] for x in items]
    need(len(ids) == windows, 'roster_windows')
    spec, arms = d['ledgers'][str(seed)], {}
    for arm in ('F', 'C'):
        role, size = ledger41.ROLE[arm]
        root, pins = Path(spec[arm]['root']), spec[arm]['pins']
        head = json.loads(files.get(root / 'HEADER.json', pins['HEADER.json']))
        rows = [json.loads(x) for x in files.get(root / 'LEDGER.jsonl', pins['LEDGER.jsonl']).splitlines()]
        need((head['packing'], head['batch_size'], head['model']['seed'], head['model']['checkpoint_sha256'], head['cache_header_sha256']) ==
             (role, size, seed, spec['checkpoint_sha256'], d['inputs']['input']['sha256']), 'ledger_role')
        need(d.get('mode') == 'made-up' or [head['frame'].get(k) for k in ('units', 'coordinates', 'score_frames')] == ['metres', 'native_center_local_xy', 30], 'ledger_frame')
        downstream.order(head, rows, items, chosen, ids)
        need(all(r['file'] == ledger41.shard(r['window_id']) for r in rows), 'ledger_file_names')
        arms[arm] = root, head, rows
    need(arms['F'][1]['frame'] == arms['C'][1]['frame'], 'ledger_frame')
    shift = measure41.Shift()
    for i in range(windows):
        for arm, take in (('F', shift.formal), ('C', shift.certificate)):
            root, head, rows = arms[arm]
            raw, _ = downstream.read_shard(files.get(root / rows[i]['file'], rows[i]['sha256']), rows[i], items[i], chosen[i], head)
            need((raw['a_type'][0], raw['o_slot'][0], raw['i_index'][0]) == (0, -1, -1), 'first_action')
            take(raw)
    out = shift.document()
    print('seed %d windows %d | S0 of C against S0 of F, mm: mean %.6f median %.6f largest %.6f' % (
        seed, out['windows'], out['mean'], out['median'], out['largest']))
    return 0 if math.isfinite(out['largest']) else 1


if __name__ == '__main__':
    a = sys.argv[2:]
    sys.exit(main(a[0], a[1], int(a[2]), int(a[3]), *a[4:]))
