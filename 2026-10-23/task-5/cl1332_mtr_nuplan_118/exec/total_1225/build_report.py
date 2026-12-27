"""REPORT_MTR_NUPLAN_DEV_PREP from DRAFT_REPORT.md, FILL.json and the records.  usage: build_report.py OUT.md"""
import json
import re
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'scoring_prelaunch'))
from doclib import Claims, T5, X, E, R  # noqa: E402
REC, B = HERE / 'records', X / 'scoring_prelaunch/r3/bundle_s06'
MD = T5 / 'cl_mainline_mtr_nuplan_dev_20261225'
MP = T5 / 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md'
CASES, SPREAD, TIES, DISP = (R / ('score_gates_%s.txt' % n) for n in ('lookc_ordercases_read2', 'lookc_spread_01', 'lookc_listdig_02', 'dispositions_02'))
FILL = json.loads((HERE / 'FILL.json').read_text(encoding='utf-8'))
NOTES = {1: '分级、范围和文件关系', 2: '我的安排或承诺', 3: '还没有结果的事项；估算的依据写在同一行', 4: '我的读法或判断', 5: '由代码、明细和回执直接读出的事实', 6: '等别人定的事项'}
c = Claims()
c.sha('C01', MD / 'CORRECTION_01_ORDER_READING_20261225.md', '8d638fd8')
c.out('C02', CASES, r'^CASE06 aee6a20420 D slot 9 .* max 1157\.3092 at cand 56 frame 30 p 0\.000000 rank 64 kept 0 .* first 1->1 .* scored mean 0\.1227 .*LARGEST$')
c.out('C03', CASES, r'^CASE07 6a728857cb D slot 16 .* max 629\.6777 at cand 58 frame 30 p 0\.000000 rank 64 kept 0 .* first 38->38 .* scored mean 0\.3015 .*LARGEST$')
c.out('C04', CASES, r'^CASE06 (?!.*LARGEST)', 14)
c.out('C05', CASES, r'^CASE07 (?!.*LARGEST)', 13)
c.out('C06', R / 'score_gates_lookc_near_extra.txt', r'^TOP1 0[67] .*"worst_order_mean_shift_mm"', 2)
c.out('C07', TIES, r'^MAP_TIES .*"A": ."exact": ."groups": 13661, "groups_that_change_input": 12756, .*"windows_that_change_input": 2496.*"groups_that_change_input": 18028, .*"windows_that_change_input": 2769')
c.line('C08', E / 'mtr_apply_20261212/DELIVERY_CL1017_20_PREP_ITEMS_20261212.md', '## 3 另外补的一样：留出施加')
c.out('C09', X / 'score_gates/ORDER_LIST_KINDS.txt', r'^ORDER_LIST f2450491.* windows 100 actions 3200 largest action number 31 same list in every window True native 100$')
c.line('C10', X / 'score_gates/gate_evidence_mtr.py', 'over=over[:200]')
c.line('C11', X / 'score_gates/remote/read_facts.sh', "windows_over=len({r['window'] for r in d['over']})")
c.out('C12', SPREAD, r'^SPREAD 06 ."by_count": ."0": 47, "1-16": 8, "112-128": 10, "17-64": 14, "65-111": 21.*"over": 3850, "share_in_top10": 0\.3223.*"windows_first_choice_over_1mm_or_switched": 15,.*"windows_with_over": 53')
c.out('C13', SPREAD, r'^SPREAD 07 ."by_count": ."0": 50, "1-16": 6, "112-128": 12, "17-64": 15, "65-111": 17.*"over": 3781, "share_in_top10": 0\.3268.*"windows_first_choice_over_1mm_or_switched": 12,.*"windows_with_over": 50')
c.out('C14', TIES, r'^MAP_TIES .*"actions_exact": 2046010, .*"actions_near": 2557474, .*"windows_exact_any": 2530, .*"windows_near_any": 2909')
c.out('C15', TIES, r'^MAP_TIES .*"C": ."windows_exact": 28, "windows_near": 31')
c.out('C16', TIES, r'^MAP_TIES .*"actions": 2563170, .*"polylines": 2238720, .*"listed_actions": 3200, .*"M1": true, "M2": true, "M3": true, "M4": true, "M5": true.*"status": "pass"')
c.out('C17', REC / 'copy.log', r'^COPIED prod_[a-z]+_s0[67] shards 2915 ', 4)
c.out('C18', REC / 'index_all.log', r' INDEX_SAME [a-z]+_s0[67] [0-9a-f]{64}$', 4)
c.out('C19', X / 'site241/out/d03_scoring_r3_01.txt', r'^FILES_OK 52$')
c.out('C20', REC / 'small_s06_b.log', r'^REHEARSAL PASS 60/60 \[\]$')
c.out('C21', REC / 'small_s06_b.log', r'^PASS R03 refused before the label file: ', 36)
c.out('C22', X / 'scoring_prelaunch/r3/test_desc_s06.txt', r'^DESCRIPTIVE PASS 6/6$')
c.out('C23', X / 'scoring_prelaunch/r3/test_desc_s07.txt', r'^DESCRIPTIVE PASS 6/6$')
c.sha('C24', B / 'DIFF_vs_bound.diff', '90d8f1a2')
c.out('C25', DISP, r'^DISPOSITIONS 20261006 PASS 16/16$')
c.out('C26', DISP, r'^DISPOSITIONS 20261007 PASS 16/16$')
c.line('C27', MD / 'JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md', '## 四　负责人签字的两句（定稿建议）')
c.sha('C28', X / 'heldout_keys/pkg/compare_keys_mtr.py', '4b8aac59')
c.sha('C29', X / 'score_gates/writeback_mtr_r2.py', '851afc9f')
c.line('C30', MP, 'use the checkpoint at completion of epoch 40 of its predesignated run')
c.line('C31', X / 'kit08/CHECKPOINT_08.json', '1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db')
c.line('C32', X / 'kit08/make_set_r3.py', "sys.exit('REFUSED: the release does not name ' + k)")
c.sha('C33', X / 's08_seed/jobs/prod_formal_s08.json', '2bb62b00')
c.sha('C34', X / 's08_seed/jobs/prod_certificate_s08.json', '511899aa')
c.sha('C71', T5 / 'cl_mainline_round_20261225_night/NOTE_TO_COORDINATOR_NUPLAN_THIRD_ORIGIN_20261225.md', 'e1c046e1')
c.out('C76', REC / 'small_s06_b.log', r'^PASS R1[3-6] ', 9)
c.out('C77', REC / 'bundle_same.txt', r'^DIFFERENT ', 1)
c.out('C83', X / 'site241/out/c42_kept_01.txt', r'^/home/thsxw/cl829_mtr_apply/run_04/WORLD\.log:53:PASS SELFTEST top1 = kept position 0 is seen .')
c.out('C35', R / 'score_gates_lookc_wheregrep_02.txt', r'^WHERE_END$')
if FILL['_todo'] and '--draft' not in sys.argv:
    sys.exit('NOT FINISHED %s' % FILL['_todo'])
for cid, kind, path, *rest in FILL['_claims_report']:
    getattr(c, {'output': 'out', 'line': 'line', 'sha': 'sha'}[kind])(cid, T5 / path, *rest)
t = (HERE / 'DRAFT_REPORT.md').read_text(encoding='utf-8')
for k, v in FILL.items():
    if isinstance(v, str):
        t = t.replace('{%s}' % k, v)
left = re.findall(r'(?<!\{)\{[A-Z][A-Z0-9_]*\}', t)
if left:
    print('UNFILLED', left)
    if '--draft' not in sys.argv:
        sys.exit(1)
for n, x in NOTES.items():
    if '[N%02d]' % n in t:
        c.note('N%02d' % n, x)
c.write(sys.argv[1], t)
