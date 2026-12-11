"""CL807 dispatch 46d78c38 section 2, seed 08: write the model bindings file under a new name that adds seed 08's final
checkpoint from its DELIVERY. Seed 07 keeps PRODUCTION_BINDINGS_CL788.json (d23bf877...), which is not touched.

Reads (PC): cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json (must be d23bf877...);
  the PC byte copy of seed 08's DELIVERY (c3e934b6..., written by Part B and read back 7/7);
  records/S08_STEP1_READINGS_JSON.txt (the decoded step-1 reading #2206 of final_checkpoint.json, the checkpoint file and
  the 08 formal header).
Checks: the DELIVERY copy names final_checkpoint.json with the digest step 1 hashed on 142; the record is seed 20261008,
  finished, 150 completed epochs, epoch 150, in the bound run folder; the checkpoint file hashed on 142 equals the record's
  sha256 and the 08 formal header's checkpoint_sha256; the original file's bytes are reproduced exactly by the dump below
  (so the new file differs only in content, not in formatting).
Writes (PC, mode "x"): cl807_wayformer_noise_production/PRODUCTION_BINDINGS_CL788_S08_20261206.json, equal to the
  original plus checkpoints["20261008"] = {epoch, path, sha256}, with "pending_checkpoint": 20261008 removed because
  that checkpoint is no longer pending. Prints both digests and the changed keys.
usage: python -I -B build_s08_bindings.py
"""
from hashlib import sha256
import json
from pathlib import Path

TASK = Path(__file__).resolve().parents[1]
T5 = TASK.parent
ORIGINAL = T5 / 'cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json'
ORIGINAL_SHA = 'd23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac'
DELIVERY = T5 / 'cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json'
DELIVERY_SHA = 'c3e934b67efe7770ce98ce75d740edd2a9d354abded27f3e43a2df8633764fe4'
STEP1 = TASK / 'records/S08_STEP1_READINGS_JSON.txt'
TARGET = TASK / 'PRODUCTION_BINDINGS_CL788_S08_20261206.json'
digest = lambda data: sha256(data).hexdigest()


def dump(doc):
    return (json.dumps(doc, indent=2, sort_keys=True, ensure_ascii=True) + '\n').encode('ascii')


def main():
    raw = ORIGINAL.read_bytes()
    if digest(raw) != ORIGINAL_SHA:
        raise SystemExit('original bindings differ from d23bf877')
    doc = json.loads(raw)
    if dump(doc) != raw:
        raise SystemExit('the dump does not reproduce the original bytes; formatting would change')
    delivery_raw = DELIVERY.read_bytes()
    if digest(delivery_raw) != DELIVERY_SHA:
        raise SystemExit('DELIVERY copy differs from c3e934b6')
    delivery = json.loads(delivery_raw)
    step1 = json.loads(STEP1.read_bytes())
    fc = delivery['artefacts']['final_checkpoint']
    record = step1['s08_final_checkpoint']['record']
    ck = step1['s08_checkpoint_file']
    formal = step1['s08_formal']
    seed = '20261008'
    checks = {
        'delivery seed and method': (delivery['seed'], delivery['method']) == (20261008, 'r7_parallel'),
        'final_checkpoint.json digest (DELIVERY vs step 1 on 142)': fc['sha256'] == step1['s08_final_checkpoint']['file_sha256']
            and fc == step1['s08_delivery']['final_checkpoint'],
        'record seed, state, epochs': (record['seed'], record['terminal_state'], record['completed_epochs'], record['epoch'])
            == (20261008, 'finished', 150, 150),
        'record path in the bound run folder': record['path'].startswith('/tmp3/thsxw_wf/train/formal-s20261008-v1/checkpoints/epoch=150-')
            and record['path'].endswith('.ckpt') and record['path'] == ck['path'],
        'checkpoint file sha256 equals the record': ck['sha256'] == record['sha256'],
        'formal header checkpoint equals the record': formal['checkpoint_sha256'] == record['sha256'] and formal['epoch'] == 150,
        'formal INDEX equals DELIVERY formal_index': formal['index_sha256'] == delivery['artefacts']['formal_index']['sha256'],
        'seed 08 not yet in checkpoints, pending names it': seed not in doc['checkpoints'] and doc['pending_checkpoint'] == 20261008,
        'launch entry for seed 08 present': doc['launch'][seed]['seed'] == 20261008,
    }
    for name, ok in checks.items():
        print('CHECK', 'PASS' if ok else 'FAIL', name)
    if not all(checks.values()):
        raise SystemExit('a check failed; nothing written')
    new = json.loads(raw)
    new['checkpoints'][seed] = dict(epoch=150, path=record['path'], sha256=record['sha256'])
    del new['pending_checkpoint']
    data = dump(new)
    changed = sorted(k for k in set(doc) | set(new) if doc.get(k) != new.get(k))
    with TARGET.open('xb') as handle:
        handle.write(data)
    if digest(TARGET.read_bytes()) != digest(data):
        raise SystemExit('readback differs')
    print('ORIGINAL', ORIGINAL_SHA, len(raw))
    print('WROTE', TARGET.name, digest(data), len(data))
    print('TOP_LEVEL_KEYS_CHANGED', changed)
    print('CHECKPOINT_20261008', json.dumps(new['checkpoints'][seed], sort_keys=True))


if __name__ == '__main__':
    main()
