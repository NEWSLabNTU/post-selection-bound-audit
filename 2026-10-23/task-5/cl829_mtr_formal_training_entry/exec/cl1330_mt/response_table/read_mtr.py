"""MTR side of the model response table: reads the stored F ledger of one seed, window by window, and hands over what the shared computing code needs.
Science text: NOTE_TO_COORDINATOR_MODEL_RESPONSE_TABLE_20261225.md (c1c9e9c7...). This file computes nothing of the table.
Output path: the registered Top-1, "the probability winner over all 64 raw queries, ties to the lowest raw ID" (registration supplement S7, line 98);
its 30 stored frames are the 30 frames J is scored on. Whole stored output: the six kept paths and their stored probabilities, in the stored order.
Labels: every place the label-free release names as closed is shut for this process before the first file is opened (labels41.close), a ledger or an input
that lies there is refused, and formal(order=False) asks no label source. The program's own reader checks the digest of each file, and that the stored
action columns are the action keys of the window, row by row (downstream.check_arrays); a window that does not fit stops the run.
Use: windows(doc, seed, limit) with doc = the parsed label-free release, or parts.json of made-up ledgers; the code folder of the read must be on sys.path."""
from types import SimpleNamespace as NS

import os

import numpy as np

import labels41
import ledger41


def outside(doc, seed):
    """No ledger and no input may lie at, below or above a closed place; said before anything is opened."""
    real = lambda x: os.path.normcase(os.path.realpath(x))
    asked = [doc['ledgers'][str(seed)][a]['root'] for a in ('F', 'O', 'C', 'O_CERT')] + [doc['inputs']['npz_root']] + [x['path'] for x in doc['inputs'].values() if isinstance(x, dict)]
    for shut in map(real, doc['labels'].get('closed', [])):
        for x in map(real, asked):
            if x == shut or x.startswith(shut + os.sep) or shut.startswith(x + os.sep):
                raise labels41.Called('label_source_in_a_label_free_run')


def windows(doc, seed, limit=None, said=lambda *_: None):
    """Yields one NS per window: window, place, kind (0 S0, 1 removal, 2 replacement), slot (0 for S0, else the slot that leaves), entrant (-1, or
    the place of the entering object in outs), slots, outs, top1 (n, 30, 2) in metres, six (n, 6, 30, 2), scores (n, 6). Rows in the ledger's own order."""
    outside(doc, seed)
    labels41.close(doc['labels'].get('closed', []))
    files = ledger41.Files()
    src = ledger41.Source(files, doc['inputs'], doc['ledgers'], doc['counts'], 'latest_consecutive_pair')
    src.roster()
    src.histories()
    src.open(seed)
    arm = src.arms[seed]['F']
    said(dict(seed=seed, checkpoint=arm.head['model']['checkpoint_sha256'], ledger={n: h for n, h in doc['ledgers'][str(seed)]['F']['pins'].items()}, windows=len(src.ids)))
    for i, (m, raw, *_) in enumerate(src.formal(seed, order=False)):
        if limit is not None and i >= limit:
            break
        kind, slot, entrant = (raw[k].astype(np.int64) for k in ('a_type', 'o_slot', 'i_index'))
        row, top = np.arange(len(kind)), raw['top1'].astype(np.int64)
        yield NS(window=m.sid, place=i, kind=kind, slot=np.where(kind == 0, 0, slot), entrant=entrant, slots=m.slots, outs=m.outs,
                 top1=raw['traj'][row, top], six=raw['kept_traj'], scores=raw['probs'][row[:, None], raw['kept_ids'].astype(np.int64)])
    said(dict(files=files.files, bytes=files.bytes))
