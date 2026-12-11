"""Builds RESULT_SOURCES.csv for session 'Planted signal design review(2)': computes SHA-256 by script and
resolves every locator against its source, printing the value read (no value is written into the CSV)."""
import csv, hashlib, json, os, re, sys
T5 = os.path.expanduser('~/mnt/task-5')
def sha(p): return hashlib.sha256(open(os.path.join(T5, p.replace('\\', '/')), 'rb').read()).hexdigest()
ST0 = r'cl739_v1_3_and_stage0_dispatch\stage0_real_output\stage0.json'
COV = r'cl739_v1_3_and_stage0_dispatch\records\coverage_run1.json'
NBR = r'cl739_v1_3_and_stage0_dispatch\records\neff_by_recording_run1.json'
RNF = r'cl750_neff_recompute\recompute_neff_run1.txt'
XRC = r'cl750_neff_recompute\cross_role_coverage_run1.txt'
OPG = r'cl756_gate_cl755_confirm\object_pair_gaps_run1.txt'
CSC = r'cl748_stage0_feasibility_stop\check_stage0_coverage_run1.txt'
DER = r'T5\cl740_family2_construction_amendment\DERIVATION_FAMILY2_FEASIBILITY_v1_2.md'
A07 = r'T5\cl782_cl739_final_package_dispatch\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_v1_0_FREEZE_CANDIDATE.md'
G749 = r'T5\cl749_gate_cl739_delivery\GATE_CL739_DELIVERY.md'
G750 = r'T5\cl750_neff_recompute\GATE_SUPP05_SUPP06_AND_RULINGS_2332.md'
G754 = r'T5\cl754_gate_cl753_review\GATE_CL753_CODEX_FINAL_REVIEW.md'
G756 = r'T5\cl756_gate_cl755_confirm\GATE_CL755_CODEX_CONFIRM.md'
FEAS = r'T5\cl748_stage0_feasibility_stop\FEASIBILITY_PAGE_STAGE0_FAMILY2.md'
# (line, zh, en, symbol, unit, nature, reg, src, kind, locator, gate)
R = [
 ('CL739', '槽位角色：保住时间延续的置换族（第二族）相对窗内置换（第一族）多保住的同一替身比例，按可行性判法换算', 'Slot role: extra same-donor retention of the continuity-preserving permutation family over within-window permutation, as the feasibility statistic', 'kappa_slot', 'ratio', 'check', DER + ':54', ST0, 'json_key', 'retention.rule.slot.kappa', G749),
 ('CL739', '候选角色：同上', 'Candidate role: same statistic', 'kappa_cand', 'ratio', 'check', DER + ':54', ST0, 'json_key', 'retention.rule.cand.kappa', G749),
 ('CL739', '槽位角色：任何窗内替身均匀的置换族所能达到的上述比例的上限', 'Slot role: upper bound of that statistic over any permutation family with uniform within-window donors', 'kappa_max_slot', 'ratio', 'descriptive', A07 + ':44', CSC, 'text_line_regex', r'line=6; regex=kappa_max = ([0-9.]+)', FEAS),
 ('CL739', '候选角色：同上的上限', 'Candidate role: same upper bound', 'kappa_max_cand', 'ratio', 'descriptive', A07 + ':44', CSC, 'text_line_regex', r'line=7; regex=kappa_max = ([0-9.]+)', FEAS),
 ('CL739', '槽位：同一对象在相邻窗口以同一角色出现的条目份额上限（2×成对数÷条目数）', 'Slot: upper bound on the share of entries whose object reappears in the adjacent window in the same role (2 x pairs / entries)', '-', 'share', 'descriptive', A07 + ':21', COV, 'json_key', 'levels.slot.upper_bound_2xlinks_over_entries', G749),
 ('CL739', '候选：同上', 'Candidate: same upper bound', '-', 'share', 'descriptive', A07 + ':21', COV, 'json_key', 'levels.cand.upper_bound_2xlinks_over_entries', G749),
 ('CL739', '动作对：同上', 'Action pair: same upper bound', '-', 'share', 'descriptive', A07 + ':21', COV, 'json_key', 'levels.action.upper_bound_2xlinks_over_entries', G749),
 ('CL739', '槽位：同一对象在同一录制的另一个窗口以同一角色再次出现的条目份额（训练加权）', 'Slot: training-weighted share of entries whose object reappears in another window of the same recording in the same role', '-', 'share', 'descriptive', A07 + ':22', COV, 'json_key', 'levels.slot.any_two.share_weighted', G749),
 ('CL739', '候选：同上（训练加权）', 'Candidate: same share, training-weighted', '-', 'share', 'descriptive', A07 + ':22', COV, 'json_key', 'levels.cand.any_two.share_weighted', G749),
 ('CL739', '动作对：同上（训练加权）', 'Action pair: same share, training-weighted', '-', 'share', 'descriptive', A07 + ':22', COV, 'json_key', 'levels.action.any_two.share_weighted', G749),
 ('CL739', '槽位：不论角色，对象在同一录制另一窗口再次出现的条目份额（训练加权）', 'Slot: training-weighted share of entries whose object reappears in another window of the same recording in either role', '-', 'percent', 'descriptive', A07 + ':27', XRC, 'text_line_regex', r'line=1; regex=weighted ([0-9.]+)%\)$', G754),
 ('CL739', '候选：不论角色，同上（训练加权）', 'Candidate: same either-role share, training-weighted', '-', 'percent', 'descriptive', A07 + ':27', XRC, 'text_line_regex', r'line=2; regex=weighted ([0-9.]+)%\)$', G754),
 ('CL739', '在可替换窗口里两种角色都出现过的（录制，对象）身份数', 'Number of (recording, object) identities seen in both roles across replaceable windows', '-', 'count', 'descriptive', A07 + ':27', XRC, 'text_line_regex', r'line=3; regex=windows: ([0-9]+)$', G754),
 ('CL739', '槽位：同一对象在各窗口收益完全相关时，训练加权均值的等效样本相对条目独立时的比例（任意两窗身份）', 'Slot: effective sample of the training-weighted mean under full within-identity correlation, relative to independent entries (any-two identities)', 'n_corr/n_ind', 'ratio', 'descriptive', A07 + ':23', COV, 'json_key', 'levels.slot.any_two.ratio_weighted', G750),
 ('CL739', '候选：同上的比例', 'Candidate: same effective-sample ratio', 'n_corr/n_ind', 'ratio', 'descriptive', A07 + ':23', COV, 'json_key', 'levels.cand.any_two.ratio_weighted', G750),
 ('CL739', '动作对：同上的比例', 'Action pair: same effective-sample ratio', 'n_corr/n_ind', 'ratio', 'descriptive', A07 + ':23', COV, 'json_key', 'levels.action.any_two.ratio_weighted', G750),
 ('CL739', '槽位等效样本降幅中来自单一录制（2021.06.14.13.29.49_veh-16）的份额', 'Share of the slot effective-sample reduction contributed by one recording (2021.06.14.13.29.49_veh-16)', '-', 'share', 'descriptive', A07 + ':44', NBR, 'json_key', 'levels.slot.cumulative.top1', G750),
 ('CL739', '去掉上述录制后槽位的等效样本比例', 'Slot effective-sample ratio with that recording removed', 'n_corr/n_ind', 'ratio', 'descriptive', A07 + ':44', RNF, 'text_line_regex', r'line=6; regex== ([0-9.]+)$', G750),
 ('CL739', '同一录制相邻评估窗口的时间间隔中位数（全部相邻对）', 'Median time gap between adjacent evaluation windows of the same recording (all adjacent pairs)', '-', 's', 'descriptive', A07 + ':26', COV, 'json_key', 'gaps_s.adjacent_all_eval_pairs.median', G749),
 ('CL739', '同上，只计两窗都有派生表的相邻对', 'Same median gap, adjacent pairs with derived tables in both windows', '-', 's', 'descriptive', A07 + ':26', COV, 'json_key', 'gaps_s.adjacent_both_derived.median', G749),
 ('CL739', '同上，只计有共同槽位对象的相邻窗口对', 'Same median gap, adjacent window pairs sharing a slot object', '-', 's', 'descriptive', A07 + ':26', COV, 'json_key', 'gaps_s.adjacent_common_slot_object.median', G749),
 ('CL739', '同一槽位对象在相邻两窗出现的对象成对，其时间间隔中位数', 'Median time gap over matched slot-object pairs in adjacent windows', '-', 's', 'descriptive', A07 + ':26', OPG, 'text_line_regex', r'line=1; regex=object pairs 605 median ([0-9.]+)s', G756),
 ('CL739', '同一候选对象在相邻两窗出现的对象成对，其时间间隔中位数', 'Median time gap over matched candidate-object pairs in adjacent windows', '-', 's', 'descriptive', A07 + ':26', OPG, 'text_line_regex', r'line=2; regex=object pairs 554 median ([0-9.]+)s', G756),
]
def resolve(src, kind, loc):
    p = os.path.join(T5, src.replace('\\', '/'))
    if kind == 'json_key':
        o = json.load(open(p, encoding='utf-8'))
        for k in loc.split('.'):
            o = o[int(k)] if isinstance(o, list) else o[k]
        return o
    m = re.match(r'line=(\d+); regex=(.*)$', loc)
    line = open(p, encoding='utf-8').read().split('\n')[int(m.group(1)) - 1]
    g = re.search(m.group(2), line)
    return g.group(1) if g else None
hdr = 'row_id,line,quantity_plain_zh,quantity_plain_en,quantity_symbol,unit,model,dataset,split,seed,nature,registration_ref,source_path,source_sha256,locator_kind,locator,status,superseded_by,reason,gate_ref'.split(',')
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'RESULT_SOURCES.csv')
bad = 0
with open(out, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(hdr)
    for i, (ln, zh, en, sym, unit, nat, reg, src, kind, loc, gate) in enumerate(R, 1):
        v = resolve(src, kind, loc)
        print('PSDR2-%03d' % i, kind, loc, '->', v)
        bad |= v is None
        w.writerow(['PSDR2-%03d' % i, ln, zh, en, sym, unit, 'AutoBot', 'nuPlan', 'dev', '-', nat, reg, 'T5\\' + src, sha(src), kind, loc, 'current', '-', '-', gate])
sys.exit(bad)
