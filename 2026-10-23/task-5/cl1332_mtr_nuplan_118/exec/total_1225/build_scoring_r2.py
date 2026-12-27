"""Second versions of the scoring walk and evidence list, from DRAFT_*_r2.md, FILL.json and the fetched records.  usage: build_scoring_r2.py OUTDIR"""
import json
import re
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'scoring_prelaunch'))
from doclib import Claims, T5, X, E, R  # noqa: E402
B = X / 'scoring_prelaunch/r3/bundle_s06/candidate_01'
OLD = E / 'mtr_scoring_20261212/bundle_s06_r2'
ENT, ACC, REGS = B / 'scoring_entries.py', B / 'access_io.py', B / 'registered_scores.py'
WFP = T5 / 'wayformer_posttraining_ports/policy31/cl1206_7b/fit241/plan.md'
MP = T5 / 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md'
WF = T5 / 'cl1001_wayformer_s07_s08_f3_scoring_prep/records'
JUD = T5 / 'cl_mainline_mtr_nuplan_dev_20261225/JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md'
COR = T5 / 'cl_mainline_mtr_nuplan_dev_20261225/CORRECTION_01_ORDER_READING_20261225.md'
REC = HERE / 'records'
F6, F7, COPY, IDX, SMALL = (REC / n for n in ('full_s06.log', 'full_s07.log', 'copy.log', 'index_all.log', 'small_s06_b.log'))
RANK, F08, F10 = R / 'score_gates_rank_01.txt', R / 'score_gates_facts_08.txt', R / 'score_gates_facts_10.txt'
ALL, DISP, TIES = R / 'score_gates_lookc_readall_02.txt', R / 'score_gates_dispositions_02.txt', R / 'score_gates_lookc_listdig_02.txt'
FILL = json.loads((HERE / 'FILL.json').read_text(encoding='utf-8'))
OLDC = json.loads((X / 'scoring_prelaunch/RESULTS_TEXT.json').read_text(encoding='utf-8'))
NOTES = {1: '分级说明、收件人和配套文件', 2: '我的安排或承诺', 3: '没有做、没有量或还没有结果的事项；要别人定的事项', 4: '我的读法或建议，等统筹定', 5: '由代码和回执直接读出的事实'}
REFUSED = r'^PASS R03 refused before the label file: '


if FILL['_todo'] and '--draft' not in sys.argv:
    sys.exit('NOT FINISHED %s' % FILL['_todo'])


def fill(name):
    t = (HERE / name).read_text(encoding='utf-8')
    for k, v in FILL.items():
        t = t.replace('{%s}' % k, v) if isinstance(v, str) else t
    left = re.findall(r'(?<!\{)\{[A-Z][A-Z0-9_]*\}', t)
    if left:
        print('UNFILLED', name, left)
        if '--draft' not in sys.argv:
            sys.exit(1)
    return t


def done(c, text, out, name):
    for n, t in NOTES.items():
        if '[N%02d]' % n in text:
            c.note('N%02d' % n, t)
    c.write(Path(out) / name, text)


def walk(out):
    c = Claims()
    c.sha('C01', ENT, 'c9097fac')
    c.sha('C02', ACC, 'bfd80d43')
    c.line('C04', ENT, "require(FORMAL is not None")
    c.out('C05', X / 'scoring_prelaunch/r3/test_units_s07.txt', r'^UNITS PASS 13/13$')
    c.line('C06', ENT, "if mode == 'a1':")
    c.line('C07', ENT, "check_preconditions(req, formal, root, mode == 'score')")
    c.line('C08', ENT, "formal.read_predictions(meta)")
    c.line('C10', ACC, "number = log_row(request, purpose, 'reserved_before_open')")
    c.line('C11', ACC, "raise ValueError('whole H5 digest differs; access unusable')")
    c.line('C12', ENT, "result, count = gate.run_gate(es, asm, F3Reader())")
    c.out('C13', WF / 'RECONCILE_REAL_F3_S07_OUTPUT_01.txt', r'^F3_READ_WINDOWS 795$')
    c.line('C14', ENT, "formal_files.collect(formal, labels, first=True, prediction_reader=read)")
    c.line('C15', ENT, "event(primary, 'formal_committed'")
    c.line('C16', ENT, "stage.radius_stage(primary, 'FORMAL_RADII'")
    c.line('C17', B / 'wfledger/scoring.py', "rigorous_enclosures='undetermined')", at=FILL['_radii_line'])
    c.line('C18', ENT, "cert = ledger_from(req['certificate'], 'certificate')")
    c.out('C19', REC / 'small_s06_b.log', r'^PASS R13 formal result survives: ', 3)
    c.line('C20', ENT, "stage.radius_stage(primary, 'CERTIFICATE_RADII'")
    c.line('C21', ACC, "json_new(destination/'READ_COUNTS.json'")
    c.out('C22', REC / 'small_s06_b.log', r'^PASS R14 residual flagged, other windows unchanged: T6 ')
    c.line('C23', ACC, "fcntl.flock(stream, fcntl.LOCK_EX)")
    c.line('C24', REGS, "self.actions.write(canonical(row)")
    c.line('C25', B / 'preconditions.py', "f3['passed'] is True and")
    c.line('C26', REGS, "receipt.update(status='owner_disposition_required'")
    c.out('C27', WF / 'RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt', r'^(READ_COUNT 2915)$')
    c.line('C28', T5 / 'cl1329_keyan11/REPORT_T1_FAULT_CL176_20261225.md', '规则**：某窗的交换增益矩阵里')
    c.out('C29', F6, REFUSED, FILL['_refusals'])
    c.out('C30', F08, r'^IDX index_[a-z]+_s0[67]\.out INDEX .* windows 2915 actions 2563170$', 4)
    c.out('C31', X / 'scoring_prelaunch/r3/test_units_s06.txt', r'^UNITS PASS 13/13$')
    c.out('C32', DISP, r'^DISPOSITIONS 2026100[67] PASS 16/16$', 2)
    c.sha('C33', OLD / 'DIFF_vs_wayformer_s07.diff')
    c.out('C34', WF / 'RECONCILE_REAL_F3_S07_OUTPUT_01.txt', r'^CHECK access_h5_digest PASS$')
    c.out('C35', WF / 'RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt', r'^CHECK access_opened_usable PASS$')
    c.out('C36', F6, r'^REHEARSAL PASS %s \[\]$' % FILL['_full_count'])
    c.out('C37', F7, r'^REHEARSAL PASS %s \[\]$' % FILL['_full_count'])
    c.sha('C40', X / 'WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225.md', '1dc26216')
    c.sha('C41', OLD / 'candidate_01/access_io.py', 'bfd80d43')
    c.out('C42', COPY, r'^COPIED prod_[a-z]+_s0[67] shards 2915 ', 4)
    c.out('C43', IDX, r' INDEX_SAME [a-z]+_s0[67] [0-9a-f]{64}$', 4)
    c.out('C44', F6, r'^PASS R01 a1')
    c.out('C54', F7, r'^PASS R01 a1')
    c.line('C45', B / 'wfledger/scoring.py', "DESCRIPTIVE = {'top1_endpoint_3s_mm'")
    c.out('C46', X / 'scoring_prelaunch/r3/test_desc_s06.txt', r'^PASS every other field and the best action are unchanged$')
    c.out('C47', F6, r'^PASS R09 independent recomputation, formal ')
    c.line('C48', B / 'order_gate.py', "object order over the line needs the investigation and the owner disposition")
    c.sha('C49', X / 'scoring_prelaunch/r3/bundle_s06/DIFF_vs_bound.diff', '90d8f1a2')
    c.out('C50', REC / 'watch241.txt', r'^.* free +%s ' % FILL['_disk'], FILL['_disk_n'])
    c.line('C51', JUD, 'Δ_MTR 在看任何策略收益之前锁定')
    c.line('C52', MP, 'use the checkpoint at completion of epoch 40 of its predesignated run')
    c.out('C53', F08, r'^TIES 0[67] .*"tied_actions": 0', 2)
    done(c, fill('DRAFT_WALK_r2.md'), out, 'WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md')


def evidence(out):
    c = Claims()
    c.line('C01', WFP, 'nuPlan F3 两比较各自均值及双侧 95% 上界严格 <0')
    c.line('C02', ENT, "persist_json(primary, backup, 'F3.json', out)")
    c.line('C03', WFP, '| nuPlan 训练及标签前验收 | 逐种子使用固定末 epoch')
    c.line('C04', ENT, "good, failures = formal_files.commit(formal")
    c.line('C05', MP, 'Formal scoring and its receipt precede certificate scoring in the same authorized access after F3')
    c.line('C06', ENT, "event(primary, 'formal_committed'")
    c.line('C07', ENT, "stage.radius_stage(primary, 'FORMAL_RADII'")
    c.line('C08', ACC, "json_new(destination/'READ_COUNTS.json'")
    c.line('C09', ACC, "valid = digest == request['h5_sha256']")
    c.line('C10', B / 'preconditions.py', FILL['_rank_line'])
    c.out('C11', RANK, r'^ecd7b45e4a027ef1a94f2232954cffd12a21798b3343300761db276abb2d4bda ')
    c.out('C12', RANK, r'^601f4c38d0de7700f162c6a36db73be0cd16928c931ec328cab0c5f8de60240e ')
    c.line('C13', B / 'packing_gate.py', "coordinate investigation needs the reviewer record and owner disposition")
    c.line('C14', X / 'REPORT_MTR_NUPLAN_118_SUPP01_CAUSE_20261224.md', '07 的 2,475 个、06 的 2,127 个，全部重算过；两颗五条判据都全过')
    c.out('C15', F6, r'^PASS R12 no coordinates and no per-query losses in the outputs ')
    c.out('C16', IDX, r' INDEX_SAME [a-z]+_s0[67] [0-9a-f]{64}$', 4)
    c.out('C19', F10, r'^B10 0[67] .*"status": "over_line"', 2)
    c.out('C20', ALL, r'^NEAR 0[67] .*"N1": true, "N2": true, "N3": true, "N4": true.*"status": "pass"', 2)
    for cid, kind, path, *rest in OLDC['CLAIMS_EVIDENCE']:
        if cid in ('C17', 'C18', 'C21', 'C22', 'C23'):
            getattr(c, {'output': 'out', 'line': 'line', 'sha': 'sha'}[kind])(cid, T5 / path, *rest)
    c.sha('C30', X / 'EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225.md', '9ccd9708')
    c.line('C31', B / 'order_gate.py', "def settled(receipt_ref, receipt, decision):")
    c.out('C32', DISP, r'^DISPOSITIONS 2026100[67] PASS 16/16$', 2)
    c.sha('C33', X / 'score_gates/writeback_mtr_r2.py', '851afc9f')
    c.out('C34', TIES, FILL['_ties_regex'])
    c.out('C35', REC / 'packing_same.txt', r'^PACKING_SAME 0[67] ', 2)
    c.out('C36', X / 'site241/out/d03_scoring_r3_01.txt', r'^FILES_OK', FILL['_files_ok_n'])
    c.line('C37', B / 'wfledger/scoring.py', "return dict(top1_endpoint_3s_mm=1000.0 * float(last))")
    c.out('C38', F6, r'^PASS R09 independent recomputation, (formal) .*"endpoint_checked": [1-9]')
    c.line('C39', COR, FILL['_cor_line'])
    c.out('C41', R / 'score_gates_lookc_readwb_01.txt', r'^WB07 r2 .*"replacements": 143158, .*"top1_changes": 22, ')
    done(c, fill('DRAFT_EVIDENCE_r2.md'), out, 'EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md')


bad = []
for f in (walk, evidence):
    try:
        f(sys.argv[1])
    except SystemExit as e:
        bad.append('%s:\n%s' % (f.__name__, e))
if bad:
    sys.exit('\n'.join(bad))
