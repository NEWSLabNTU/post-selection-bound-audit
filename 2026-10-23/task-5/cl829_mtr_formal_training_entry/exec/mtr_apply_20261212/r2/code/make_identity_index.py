"""Window identity index from the MTR inputs: INDEX.json in the accepted history-cache schema, so index_mtr_ledger.py runs unchanged where no
Wayformer history cache exists (held-out).  Label-free; opens only WINDOWS.jsonl, the INPUT.json files and the attribute table.
usage: python -B make_identity_index.py INPUT_DIR WINDOWS_JSONL_SHA256 ATTRIBUTES_CSV ATTRIBUTES_SHA256 OUT_DIR(must not exist)
Windows keep the input order.  Object ids come from the built inputs, whose members the input builder compared with the split's 14-slot cache."""
import sys
from pathlib import Path

import load_heldout as LH
import mtr_windows as MW
from cl162 import features_v1 as FV
from wfledger import history as HC, storage as ST


def build(directory, windows_sha, attributes_csv, attributes_sha, out):
    raw = Path(attributes_csv).read_bytes()
    MW.need(ST.digest(raw) == attributes_sha, 'attribute table digest differs')
    attributes = LH.read_attributes(raw)
    metas = MW.load_inputs(FV, ST, directory, windows_sha)
    MW.need({MW.label_key(m['window_key']) for m in metas.values()} == set(attributes), 'attribute table covers other windows')
    rows = [dict(window_id=w, key=m['window_key'], vehicle_day=attributes[MW.label_key(m['window_key'])][1], coverage='mtr-input', slot_ids=m['slot_ids'], candidate_ids=m['cand_ids'],
                 shard_sha256=m['history_sha256'], history_sha256=m['history_sha256']) for w, m in metas.items()]
    out = Path(out)
    out.mkdir()
    ST.json_new(out / 'INDEX.json', dict(schema='cl787-history-v1', K=HC.K, slots=HC.SLOTS, bindings=dict(windows_jsonl_sha256=windows_sha, attributes_sha256=attributes_sha,
                                                                                                       producer='make_identity_index.py ' + ST.file_sha(__file__)), windows=rows))
    sha = ST.file_sha(out / 'INDEX.json')
    HC.load_cache_index(out, sha)
    return sha, len(rows)


if __name__ == '__main__':
    print('IDENTITY_INDEX %s windows %d' % build(*sys.argv[1:6]))
