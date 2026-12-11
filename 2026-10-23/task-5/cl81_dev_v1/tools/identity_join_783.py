"""CL v0.81 P1(f): T / R / H identity join of the 783 missing dev-v1 ego anchors (DRAFT_NOT_FROZEN).

Independent of the filter confirmation: confirmation answers "does the missing ego follow the conversion rule",
this join answers "is an evaluation object missing".
  H = ego records present in the dev-v1 H5 (receipt 49df3b1b: manifest minus the 783 missing; checker identity table).
  T = registered dev scoring-eligibility list (prompt: eligibility_v1_0_1's output on dev).  Searched: not found ->
      every item T = 未知.  Shown separately and labelled as an alternative source (待裁定 whether it is T): Task B's
      frozen selection rule, under which every one of the 2,915 anchors had a valid ego on all 51 sampled frames of
      [-2 s, +3 s] (enumerate_dev_anchors.py 6d014c7f L144-151, L152-165, L322).
  R = T restricted by the pre-registered history-availability rule (INTERFACE_ALIGNMENT v0.79.1 cdf34063 §4 CV: at
      least one pair of consecutive valid history frames in the 21-frame window).  On the converted scene this needs
      the ego history valid mask -> not local -> 未知 (需另批只读读取).  Task B's DB-side validity (alternative,
      labelled) implies the anchor and anchor-0.1 s frames valid -> 属于.
Three states only: 属于 / 不属于 / 未知; 未知 is never written as 不属于.
Writes evidence/IDENTITY_JOIN_783_DRAFT.csv and .json (new files, 'xb')."""
import csv
import hashlib
import io
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EV = HERE.parent / 'evidence'
RECEIPT = (Path(r'D:\Codex\2026-10-23\task-5\cl75_driver_v4\stage_c\evidence\receipt_reads\dev-v1_BATCH_RECEIPT.json'),
           '49df3b1b7524ad418624112f489a2c769bd02fa62bb2ff74f6f355339ff48eb6')
MANIFEST = (Path(r'D:\Codex\2026-10-23\task-5\cl63_serial_driver\dev_inputs\dev_scene_manifest.json'),
            '31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75')
TASK_B = (Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_B\outputs\dev_anchors.csv'),
          'fbd23945ec9d103de62f61174c8f7a61fdd9ea5dd26aab8d122a4798b1c61890')
TASK_B_CODE = (Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_B\repro\enumerate_dev_anchors.py'),
               '6d014c7f71e6dfd1e3a1018e75572f948fa1238fcfb6952e59777e45e43596d2')
ELIG_CODE = (Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_A\code\eligibility_v1_0_1.py'),
             '0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945')
IN, OUT_, UNK = '属于', '不属于', '未知'


def bound(pair):
    raw = pair[0].read_bytes()
    if hashlib.sha256(raw).hexdigest() != pair[1]:
        raise SystemExit('SHA mismatch: %s' % pair[0])
    return raw


def main():
    rx = json.loads(bound(RECEIPT))
    man = json.loads(bound(MANIFEST))
    bound(TASK_B_CODE)
    bound(ELIG_CODE)
    tb = {(r['recording_id'], int(r['actual_anchor_timestamp_us'])): r
          for r in csv.DictReader(io.StringIO(bound(TASK_B).decode('utf-8')))}
    anchors = {(s['recording_id'], int(s['actual_anchor_timestamp_us'])): s for s in man['scenes']}
    missing = rx['dev']['ego_missing']
    miss_keys = {(e['recording_id'], e['actual_anchor_timestamp_us']) for e in missing}
    H = set(anchors) - miss_keys
    checks = {'manifest_eq_task_b_anchors': set(anchors) == set(tb), 'anchors': len(anchors),
              'missing': len(miss_keys), 'missing_subset_of_anchors': miss_keys <= set(anchors),
              'H_count': len(H), 'H_eq_receipt_ego_records': len(H) == rx['dev']['ego_records'] == 2132}
    rows = []
    for e in sorted(missing, key=lambda e: (e['recording_id'], e['actual_anchor_timestamp_us'])):
        key = (e['recording_id'], e['actual_anchor_timestamp_us'])
        b = tb.get(key)
        rows.append({
            'recording_id': key[0], 'actual_anchor_timestamp_us': key[1], 'scenario_id': e['scenario_id'],
            'export_name': e['export_name'], 'receipt_category': e['category'], 'records_in_scene': e['records_in_scene'],
            'vehicle_day': b['vehicle_day'] if b else '',
            'in_frozen_dev_anchors': IN if key in anchors else OUT_,
            'H_ego_record_present': OUT_,
            'T_registered_eligibility_v1_0_1': UNK,
            'T_reason': 'eligibility_v1_0_1 dev output 未找到',
            'R_history_rule_v0_79_1_s4': UNK,
            'R_reason': 'converted-scene ego history valid mask not local (需另批只读读取)',
            'T_alt_taskB_rule': IN if b and b.get('ego_minus2_plus3_sha256') else UNK,
            'R_alt_taskB_db_validity': IN if b and b.get('ego_minus2_plus3_sha256') else UNK,
            'alt_note': 'alternative source, 待裁定 whether it is T/R; DB ego pose validity, not the converted track valid flag',
            'model_timestamps_sha256': b['sampled_81_timestamps_sha256'] if b else ''})

    def tally(col):
        n_in = sum(r[col] == IN for r in rows)
        n_unk = sum(r[col] == UNK for r in rows)
        return {'determined_gap': n_in, 'possible_gap_upper_bound': n_in + n_unk, 'unknown': n_unk,
                'not_member': sum(r[col] == OUT_ for r in rows)}
    summary = {
        'scope': '本次 dev 锚点范围内（2,915 个冻结 dev 锚点）; T ⊆ 2,915 not proven for the registered T -> not a full T/R coverage report',
        'T_minus_H_registered': tally('T_registered_eligibility_v1_0_1'),
        'R_minus_H_registered': tally('R_history_rule_v0_79_1_s4'),
        'T_minus_H_alt_taskB_exact': tally('T_alt_taskB_rule'),
        'R_minus_H_alt_taskB_exact': tally('R_alt_taskB_db_validity'),
        'T_subset_of_frozen_anchors': {
            'registered_T': '未证明（T 来源未找到）',
            'alt_taskB': 'Task B: 29,427 windows passed [-2,+3] ego eligibility, 2,915 selected (TASK_B_REPORT L10, L13); '
                         'if T is every eligible dev window, T is not contained in the frozen anchors'}}
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    data_csv = buf.getvalue().encode('utf-8')
    doc = {'schema': 'cl81-identity-join-783-v1', 'status': 'DRAFT_NOT_FROZEN',
           'sources': {str(p): s for p, s in (RECEIPT, MANIFEST, TASK_B, TASK_B_CODE, ELIG_CODE)},
           'checks': checks, 'summary': summary, 'csv': 'IDENTITY_JOIN_783_DRAFT.csv',
           'csv_sha256': hashlib.sha256(data_csv).hexdigest(), 'rows': len(rows)}
    with open(EV / 'IDENTITY_JOIN_783_DRAFT.csv', 'xb') as h:
        h.write(data_csv)
    data = json.dumps(doc, indent=1, ensure_ascii=False, sort_keys=True).encode('utf-8')
    with open(EV / 'IDENTITY_JOIN_783_DRAFT.json', 'xb') as h:
        h.write(data)
    print(json.dumps({'checks': checks, 'summary': summary, 'csv_sha256': doc['csv_sha256'],
                      'json_sha256': hashlib.sha256(data).hexdigest()}, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
