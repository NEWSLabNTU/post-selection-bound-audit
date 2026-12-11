"""CL v0.84 P3: independent local recompute of the 30 scoring-frame assertion over the 2,915 frozen dev anchors.
Writes SCORING_FRAMES_ASSERTION_2915.json (new file, 'xb').

Input: cl82_dev_v1_evidence/R2_ELIGIBILITY_2915.csv, SHA checked against the CL v0.82 report binding first.
Per row (approval note clause 3 / annex B): ego_valid_81 is the per-frame mask of the ego track's state.valid
(remote_cl82.py L482-484: '1' if bool(v) else '0'); check its length is 81 and every character is '0' or '1'; parse
T_in strictly ('True' / 'False', anything else is an error); scoring frames are scene frames 21-50 (anchor = frame 20;
+0.1 .. +3.0 s at 10 Hz, protocol V1.2 L51), i.e. mask[21:51]; assert scoring_valid_frames_21_50 equals the count of
'1' in mask[21:51]; then all30 = mask[21:51] == '1' * 30 and compare with T_in.  Also recorded: the frozen
function's own scoring-window condition (eligibility_v1_0_1.py L240, np.any(future_mask)) recomputed from the same
mask, to count the rows where the two criteria could differ."""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T5 = ROOT.parent
CSV = T5 / 'cl82_dev_v1_evidence' / 'R2_ELIGIBILITY_2915.csv'
CSV_SHA = 'bcc3950b9e13670b368f5ade3b062855e365ab834e449084883cace53b57c2e0'  # CL82_REPORT.md §8 L334
ANCHOR, FIRST, LAST = 20, 21, 50
BOOL = {'True': True, 'False': False}
ANNEX_B = {'rows': 2915, 'mask_len_81': 2915, 'all30': 2915, 'all81': 2915, 'diff_vs_T_in': 0,
           'H_in_true': 2132, 'H_in_false': 783, 'H_false_moving_lt_2m': 783, 'H_true_moving_ge_2m': 2132}


def parse_bool(value, field, idx):
    if value not in BOOL:
        raise ValueError('row %s: %s=%r is not True/False' % (idx, field, value))
    return BOOL[value]


def main():
    raw = CSV.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != CSV_SHA:
        raise SystemExit('input CSV SHA %s differs from the CL82 binding %s' % (digest, CSV_SHA))
    rows = list(csv.DictReader(raw.decode('utf-8-sig').splitlines()))
    items, problems = [], []
    for r in rows:
        idx, m = r['idx'], r['ego_valid_81']
        problem = []
        if len(m) != 81:
            problem.append('mask length %d' % len(m))
        if set(m) - {'0', '1'}:
            problem.append('mask characters %s' % sorted(set(m) - {'0', '1'}))
        t_in = parse_bool(r['T_in'], 'T_in', idx)
        h_in = parse_bool(r['H_in'], 'H_in', idx)
        scoring = m[FIRST:LAST + 1]
        n_valid = scoring.count('1')
        if int(r['scoring_valid_frames_21_50']) != n_valid:
            problem.append('scoring_valid_frames_21_50=%s != %d' % (r['scoring_valid_frames_21_50'], n_valid))
        if r['history_valid_mask_0_20'] != m[0:ANCHOR + 1]:
            problem.append('history_valid_mask_0_20 differs from mask[0:21]')
        if parse_bool(r['ego_valid_at_anchor'], 'ego_valid_at_anchor', idx) != (m[ANCHOR] == '1'):
            problem.append('ego_valid_at_anchor differs from mask[20]')
        all30 = len(scoring) == 30 and n_valid == 30
        any30 = n_valid > 0
        if problem:
            problems.append({'idx': idx, 'scenario_id': r['scenario_id'], 'problems': problem})
        items.append({'idx': int(idx), 'scenario_id': r['scenario_id'], 'mask_len': len(m),
                      'scoring_frames_valid': n_valid, 'all_30_scoring_frames_valid': all30, 'all_81_valid': m == '1' * 81,
                      'L240_any_scoring_frame_valid': any30, 'T_in': t_in, 'all30_eq_T_in': all30 == t_in,
                      'H_in': h_in, 'summary_moving_distance': float(r['summary_moving_distance'])})
    n = len(items)
    summary = {
        'rows': n, 'mask_len_81': sum(i['mask_len'] == 81 for i in items), 'rows_with_problems': len(problems),
        'all_30_scoring_frames_valid': sum(i['all_30_scoring_frames_valid'] for i in items),
        'all_81_valid': sum(i['all_81_valid'] for i in items),
        'T_in_true': sum(i['T_in'] for i in items), 'T_in_false': sum(not i['T_in'] for i in items),
        'differences_all30_vs_T_in': sum(not i['all30_eq_T_in'] for i in items),
        'rows_where_L240_any_differs_from_all30': sum(i['L240_any_scoring_frame_valid'] != i['all_30_scoring_frames_valid']
                                                     for i in items),
        'H_in_true': sum(i['H_in'] for i in items), 'H_in_false': sum(not i['H_in'] for i in items),
        'H_false_moving_lt_2m': sum(not i['H_in'] and i['summary_moving_distance'] < 2.0 for i in items),
        'H_true_moving_ge_2m': sum(i['H_in'] and i['summary_moving_distance'] >= 2.0 for i in items)}
    mine = {'rows': summary['rows'], 'mask_len_81': summary['mask_len_81'], 'all30': summary['all_30_scoring_frames_valid'],
            'all81': summary['all_81_valid'], 'diff_vs_T_in': summary['differences_all30_vs_T_in'],
            'H_in_true': summary['H_in_true'], 'H_in_false': summary['H_in_false'],
            'H_false_moving_lt_2m': summary['H_false_moving_lt_2m'], 'H_true_moving_ge_2m': summary['H_true_moving_ge_2m']}
    doc = {'schema': 'cl84-scoring-frames-assertion-v1', 'status': 'DRAFT_NOT_FROZEN',
           'attribution': '委托方已报告本地核验结果（批准附言附 B，审查方在用户 13:57 消息之后的回复中完成，确切时刻未记录，'
                          '未存脚本、未记输入 SHA）；本文件为执行方独立复算，不引用其结果作依据',
           'input': {'path': str(CSV), 'sha256': digest, 'bytes': len(raw),
                     'bound_by': 'CL82_REPORT.md §8 L334 (R2_ELIGIBILITY_2915.csv)'},
           'script': {'path': str(Path(__file__).resolve()), 'sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},
           'method': {'reader': "csv.DictReader over the bytes decoded as 'utf-8-sig'",
                      'mask': "ego_valid_81: 81 chars '0'/'1', from ego state.valid (remote_cl82.py L482-484)",
                      'booleans': "T_in / H_in / ego_valid_at_anchor parsed strictly: 'True' or 'False', otherwise error",
                      'scoring_frames': 'mask[21:51] = scene frames 21..50 (anchor frame 20; +0.1..+3.0 s at 10 Hz)',
                      'assertion': "mask[21:51] == '1' * 30, compared with T_in",
                      'consistency': 'scoring_valid_frames_21_50 == count of 1 in mask[21:51]; history_valid_mask_0_20 == '
                                     'mask[0:21]; ego_valid_at_anchor == (mask[20] == 1)'},
           'summary': summary, 'problems': problems,
           'comparison_with_annex_b_report': {'annex_b_reported': ANNEX_B, 'recomputed': mine,
                                              'equal': ANNEX_B == mine},
           'scope_note': 'covers only the 2,915 frozen dev anchors (冻结 2,915 锚点范围内); no frozen function is changed',
           'items': items}
    body = json.dumps(doc, indent=1, ensure_ascii=False, sort_keys=True).encode('utf-8')
    with open(ROOT / 'SCORING_FRAMES_ASSERTION_2915.json', 'xb') as h:
        h.write(body)
    print(json.dumps({'written': 'SCORING_FRAMES_ASSERTION_2915.json', 'sha256': hashlib.sha256(body).hexdigest(),
                      'script_sha256': doc['script']['sha256'], 'summary': summary,
                      'annex_b_equal': doc['comparison_with_annex_b_report']['equal']}, ensure_ascii=False))


if __name__ == '__main__':
    main()
