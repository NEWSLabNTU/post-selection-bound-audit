"""CL v0.81 P1(c): R14 draft run over the 14 EXCEPTION_IN_NATIVE_LOG items of the dev-v1 receipt with LOCAL evidence
only.  native.log is not local (only the <=5 filtered lines per item that dev_judgement copied into the receipt, in the
order exc + noc, without line numbers), so every item is UNVERIFIED by construction.  This is a dry run of the rule
on real inputs, not a release; nothing is mapped.  Writes evidence/R14_DRYRUN_14_DRAFT.json (new file, 'xb')."""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import r14_rule as R  # noqa: E402

RECEIPT = Path(r'D:\Codex\2026-10-23\task-5\cl75_driver_v4\stage_c\evidence\receipt_reads\dev-v1_BATCH_RECEIPT.json')
RECEIPT_SHA = '49df3b1b7524ad418624112f489a2c769bd02fa62bb2ff74f6f355339ff48eb6'
ANCHOR_INDEX = 20  # base_dataset c190bd89 L315 current_time_index = past_len - 1; W.CONFIG past_len 21 (E 74afc0e0 L41)


def main():
    raw = RECEIPT.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == RECEIPT_SHA
    rx = json.loads(raw)
    items = [e for e in rx['dev']['ego_missing'] if e['category'] == 'EXCEPTION_IN_NATIVE_LOG']
    assert len(items) == 14
    rows = []
    for e in items:
        item = {'scenario_id': e['scenario_id'], 'export_name': e['export_name'], 'anchor_index': ANCHOR_INDEX,
                'records_in_scene': e['records_in_scene'], 'category': e['category']}
        r = R.evaluate(item, None)
        r['receipt_excerpt'] = {'native_log_lines_as_in_receipt': e['native_log_lines'],
                                'receipt_order_note': 'serial_driver.py L480 stores (exc + noc)[:5]: the receipt order is '
                                                      'exception lines first by construction, not the log order',
                                'records_in_scene_from_receipt': e['records_in_scene']}
        r['recording_id'], r['actual_anchor_timestamp_us'] = e['recording_id'], e['actual_anchor_timestamp_us']
        rows.append(r)
    doc = {'schema': 'cl81-r14-dryrun-v1', 'status': 'DRAFT_NOT_FROZEN', 'rule': 'R14 (待裁定)',
           'receipt': {'path': str(RECEIPT), 'sha256': RECEIPT_SHA},
           'note': 'dry run on local evidence; no item is mapped or released; native.log needs a separately approved '
                   'read-only read',
           'result_counts': {k: sum(r['result'] == k for r in rows) for k in ('MAPPED', 'NOT_MAPPED', 'UNVERIFIED')},
           'items': rows}
    data = json.dumps(doc, indent=1, ensure_ascii=False, sort_keys=True).encode('utf-8')
    with open(HERE.parent / 'evidence' / 'R14_DRYRUN_14_DRAFT.json', 'xb') as h:
        h.write(data)
    print(json.dumps({'written': 'evidence/R14_DRYRUN_14_DRAFT.json', 'sha256': hashlib.sha256(data).hexdigest(),
                      'result_counts': doc['result_counts']}))


if __name__ == '__main__':
    main()
