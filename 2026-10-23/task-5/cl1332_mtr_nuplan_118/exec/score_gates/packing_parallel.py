"""The two packings of one seed compared with the accepted functions (wfledger.packing.compare_window, Ledger.read_predictions), several windows at a time.
Same checks, same files, same bytes as wfledger.packing.compare_ledgers; only the windows are read by a pool of processes and written in the registered order.
usage: PYTHONPATH=bundle python -B packing_parallel.py FORMAL_INDEX FORMAL_SHA CERT_INDEX CERT_SHA DESTINATION(new) WORKERS [LIMIT]   CPU only; opens no label."""
import gc
import json
import sys
import time
from multiprocessing import get_context
from pathlib import Path

from wfledger import packing as K
from wfledger.ledger import Ledger
from wfledger.storage import canonical, file_sha, json_new

IDENTITY = ('window_id', 'key', 'vehicle_day', 'slot_ids', 'candidate_ids', 'actions', 'input_sha256')
FORMAL = CERTIFICATE = None


def one(i):
    left, right = FORMAL.windows[i], CERTIFICATE.windows[i]
    if any(left[k] != right[k] for k in IDENTITY):
        raise ValueError('paired window or action identity differs')
    out, flips, maximum = [], 0, 0.0
    for identity, input_hash, row in zip(left['actions'], left['input_sha256'], K.compare_window(FORMAL.read_predictions(left), CERTIFICATE.read_predictions(right))):
        out.append(dict(window_id=left['window_id'], action=identity, input_sha256=input_hash, **row))
        flips += row['top1_flip']
        maximum = max(row['max_xy_mm'], maximum)
    return i, b''.join(canonical(x) + b'\n' for x in out), len(out), flips, maximum


def main(v):
    global FORMAL, CERTIFICATE
    t0 = time.time()
    if Path(v[0]).resolve() == Path(v[2]).resolve():
        raise ValueError('formal and certificate must use distinct ledger roots')
    FORMAL, CERTIFICATE = Ledger(v[0], v[1]), Ledger(v[2], v[3])
    common = ('model', 'cache_sha256', 'code_sha256', 'K', 'slots', 'store')
    if FORMAL.header['packing'] != 'formal' or CERTIFICATE.header['packing'] != 'certificate' or any(FORMAL.header[x] != CERTIFICATE.header[x] for x in common):
        raise ValueError('paired ledger identities or roles differ')
    if len(FORMAL.windows) != len(CERTIFICATE.windows):
        raise ValueError('paired window counts differ')
    dest, n = Path(v[4]), int(v[6]) if len(v) > 6 else len(FORMAL.windows)
    dest.mkdir()
    gc.freeze()
    path, flips, count, maximum = dest / 'DIFFERENCES.jsonl', 0, 0, 0.0
    with open(path, 'xb') as f, get_context('fork' if sys.platform != 'win32' else 'spawn').Pool(int(v[5])) as pool:
        for i, raw, a, b, c in pool.imap(one, range(n), chunksize=1):
            f.write(raw)
            count, flips, maximum = count + a, flips + b, max(maximum, c)
            if i % 100 == 99:
                print(json.dumps(dict(windows=i + 1, seconds=round(time.time() - t0, 1))), flush=True)
    receipt = dict(schema='cl787-packing-v1', formal_sha256=v[1], certificate_sha256=v[3], differences_sha256=file_sha(path), status=K.coordinate_status(maximum), max_xy_mm=maximum,
                   top1_flips=flips, actions=count)
    json_new(dest / 'RECEIPT.json', receipt)
    print('PACKING', json.dumps(dict(receipt, receipt_sha256=file_sha(dest / 'RECEIPT.json'), windows=n, seconds=round(time.time() - t0, 1)), sort_keys=True), flush=True)


if __name__ == '__main__':
    main(sys.argv[1:])
