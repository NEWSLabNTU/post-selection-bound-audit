"""Assemble the three development-scoring documents from drafts, the claim table and the stored results.  usage: build_scoring.py SUFFIX"""
import json
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from doclib import Claims, T5, X, E, R  # noqa: E402
S, HERE = sys.argv[1], Path(__file__).resolve().parent
B = E / 'mtr_scoring_20261212/bundle_s06_r2/candidate_01'
ENT, ACC, REGS = B / 'scoring_entries.py', B / 'access_io.py', B / 'registered_scores.py'
WFP = T5 / 'wayformer_posttraining_ports/policy31/cl1206_7b/fit241/plan.md'
MP = T5 / 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md'
CL = T5 / 'cl1108_ruling_mtr_nuplan_s06_first_and_correction/RULING_CL1108_MTR_NUPLAN_S06_FIRST_AND_CORRECTION.md'
WF = T5 / 'cl1001_wayformer_s07_s08_f3_scoring_prep/records'
REH = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log/6931_10.4.42.241/stdout.txt'
TL = X / 'heldout_prep/TIMELINE_01.txt'
RANK = R / 'score_gates_rank_01.txt'
RES = json.loads((HERE / 'RESULTS_TEXT.json').read_text(encoding='utf-8'))
SEQ = r'^PASS R07 formal committed before the certificate '
NOTES = {1: '分级说明、收件人和配套文件', 2: '我的安排或承诺', 3: '没有查、没有量或还没有结果的事项；估算的依据写在同一行', 4: '我的读法或建议，等统筹定', 5: '由代码和回执直接读出的事实'}


def note(c, text):
    for n, t in NOTES.items():
        if '[N%02d]' % n in text:
            c.note('N%02d' % n, t)


def fill(name):
    text = (HERE / name).read_text(encoding='utf-8')
    for k, v in RES.items():
        text = text.replace('{%s}' % k, v) if isinstance(v, str) else text
    left = re.findall(r'(?<!\{)\{[A-Z][A-Z0-9_]*\}', text)
    if left:
        sys.exit('%s: unfilled %s' % (name, left))
    return text


def apply():
    c = Claims()
    c.line('C01', WFP, '| nuPlan 训练及标签前验收 | 逐种子使用固定末 epoch')
    c.out('C02', WF / 'RECONCILE_REAL_F3_S07_OUTPUT_01.txt', r'^EVENTS .*2026-12-08T00:28:49\.503743.*2026-12-08T00:49:44\.218091')
    c.out('C03', WF / 'RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt', r'^EVENTS .*2026-12-08T01:46:58\.382650.*2026-12-08T04:17:07\.898987')
    c.line('C04', MP, 'One authorized usable checkpoint can support its own native error')
    c.line('C05', MP, 'calculate and lock that scale before computing or seeing any formal or certificate policy gain')
    c.line('C06', CL, '行，那就06先往下走。', at=18)
    c.line('C07', MP, '| Three eligible development systems | Under later release: own F3 dispositions')
    c.line('C08', WFP, 'nuPlan F3 两比较各自均值及双侧 95% 上界严格 <0')
    c.line('C09', MP, 'Formal scoring and its receipt precede certificate scoring in the same authorized access after F3')
    c.line('C10', B / 'preconditions.py', "f3['passed'] is True and")
    c.out('C11', REH, r'^REHEARSAL PASS 40/40 \[\]$')
    c.out('C12', HERE / 'test_units_s07_bound.txt', RES['UNIT_REGEX'])
    c.out('C13', WF / 'RECONCILE_REAL_F3_S07_OUTPUT_01.txt', r'^CHECK access_h5_digest PASS$')
    c.out('C14', WF / 'RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt', r'^(READ_COUNT 2915)$')
    c.out('C15', REH, r'^PASS R05 every label window read once ', 2)
    c.out('C16', REH, r'^PASS R13 formal result survives: certificate_read ')
    c.line('C17', B / 'wfledger/scoring.py', "rigorous_enclosures='undetermined')", at=RES['RADII_LINE'])
    c.line('C18', T5 / 'cl1329_keyan11/REPORT_T1_FAULT_CL176_20261225.md', '规则**：某窗的交换增益矩阵里')
    c.out('C19', REH, r'^PASS R03 refused before the label file: ', RES['REFUSALS'])
    c.line('C20', X / 'REPORT_MTR_NUPLAN_118_SUPP01_CAUSE_20261224.md', '07 的 2,475 个、06 的 2,127 个，全部重算过；两颗五条判据都全过')
    c.out('C21', TL, r'^08 development on GPU1: checks 1\.8 h, formal 2\.2 to 3\.5 h, certificate 10\.4 to 23\.2 h, cause 5\.0 to 7\.4 h, together 19\.5 to 36\.0 h$')
    c.out('C22', TL, r'^held-out, three seeds: formal 12\.6 to 20\.4 h, certificate 60\.6 to 135\.2 h, cause 29\.3 to 43\.1 h$')
    c.out('C23', TL, r'GPU1 only: 93 to 192 h, 3\.9 to 8\.0 days$')
    c.out('C24', RANK, r'^ecd7b45e4a027ef1a94f2232954cffd12a21798b3343300761db276abb2d4bda ')
    c.out('C25', RANK, r'^601f4c38d0de7700f162c6a36db73be0cd16928c931ec328cab0c5f8de60240e ')
    c.line('C26', T5 / 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/signatures_v2/SIGNATURE_A_NUPLAN.md', 'The owner signs nuPlan §8.6 and its dependencies')
    c.out('C27', R / 's08_ckpt_local_01.txt', r'^TENSORS ."state": 842, "checked": 842, "wrong": 0, "missing": 0')
    c.out('C28', R / 's08_checks_start_01.txt', r'^2026-12-25T16:07:24\+08:00 start gpu0_formal_off_s08 try 1$')
    c.sha('C65', X / 's08_seed/jobs/prod_formal_s08.json')
    c.sha('C66', X / 's08_seed/jobs/prod_certificate_s08.json')
    c.sha('C62', B.parent / 'DIFF_vs_wayformer_s07.diff')
    c.out('C63', WF / 'RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt', r'^CHECK no_failure_files PASS$')
    c.out('C64', WF / 'RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt', r'^CHECK formal_receipt_passed_primary_equals_backup PASS$')
    c.out('C61', R / 's08_checks_read_05.txt', r'^PASS K4[fc] equal 18832 of 18832$', 2)
    for cid, kind, path, *rest in RES['CLAIMS_APPLY']:
        getattr(c, {'output': 'out', 'line': 'line', 'sha': 'sha'}[kind])(cid, T5 / path, *rest)
    return c


def walk():
    c = Claims()
    c.sha('C01', ENT, 'c9097fac')
    c.sha('C02', ACC, 'bfd80d43')
    c.line('C04', ENT, "require(FORMAL is not None")
    c.out('C05', HERE / 'test_units_s07_bound.txt', RES['UNIT_REGEX'])
    c.line('C06', ENT, "if mode == 'a1':")
    c.line('C07', ENT, "check_preconditions(req, formal, root, mode == 'score')")
    c.line('C08', ENT, "formal.read_predictions(meta)")
    c.out('C09', REH, r'^PASS R04 scoring runs ', 2)
    c.line('C10', ACC, "number = log_row(request, purpose, 'reserved_before_open')")
    c.line('C11', ACC, "raise ValueError('whole H5 digest differs; access unusable')")
    c.line('C12', ENT, "result, count = gate.run_gate(es, asm, F3Reader())")
    c.out('C13', WF / 'RECONCILE_REAL_F3_S07_OUTPUT_01.txt', r'^F3_READ_WINDOWS 795$')
    c.line('C14', ENT, "formal_files.collect(formal, labels, first=True, prediction_reader=read)")
    c.line('C15', ENT, "event(primary, 'formal_committed'")
    c.line('C16', ENT, "stage.radius_stage(primary, 'FORMAL_RADII'")
    c.line('C17', B / 'wfledger/scoring.py', "rigorous_enclosures='undetermined')", at=RES['RADII_LINE'])
    c.line('C18', ENT, "cert = ledger_from(req['certificate'], 'certificate')")
    c.out('C19', REH, r'^PASS R13 formal result survives: ', 3)
    c.line('C20', ENT, "stage.radius_stage(primary, 'CERTIFICATE_RADII'")
    c.line('C21', ACC, "json_new(destination/'READ_COUNTS.json'")
    c.out('C22', REH, r'^PASS R14 residual flagged, other windows unchanged: T6 ')
    c.line('C23', ACC, "fcntl.flock(stream, fcntl.LOCK_EX)")
    c.line('C24', REGS, "self.actions.write(canonical(row)")
    c.line('C25', B / 'preconditions.py', "f3['passed'] is True and")
    c.line('C26', REGS, "receipt.update(status='owner_disposition_required'")
    c.out('C27', WF / 'RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt', r'^(READ_COUNT 2915)$')
    c.line('C28', T5 / 'cl1329_keyan11/REPORT_T1_FAULT_CL176_20261225.md', '规则**：某窗的交换增益矩阵里')
    c.out('C29', REH, r'^PASS R03 refused before the label file: ', RES['REFUSALS'])
    c.sha('C33', B.parent / 'DIFF_vs_wayformer_s07.diff')
    c.out('C34', WF / 'RECONCILE_REAL_F3_S07_OUTPUT_01.txt', r'^CHECK access_h5_digest PASS$')
    c.out('C35', WF / 'RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt', r'^CHECK access_opened_usable PASS$')
    for cid, kind, path, *rest in RES['CLAIMS_WALK']:
        getattr(c, {'output': 'out', 'line': 'line', 'sha': 'sha'}[kind])(cid, T5 / path, *rest)
    return c


def evidence():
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
    c.line('C10', B / 'preconditions.py', "== (gate, 'pass', 'production', ws)")
    c.out('C11', RANK, r'^ecd7b45e4a027ef1a94f2232954cffd12a21798b3343300761db276abb2d4bda ')
    c.out('C12', RANK, r'^601f4c38d0de7700f162c6a36db73be0cd16928c931ec328cab0c5f8de60240e ')
    c.line('C13', B / 'packing_gate.py', "coordinate investigation needs the reviewer record and owner disposition")
    c.line('C14', X / 'REPORT_MTR_NUPLAN_118_SUPP01_CAUSE_20261224.md', '07 的 2,475 个、06 的 2,127 个，全部重算过；两颗五条判据都全过')
    c.out('C15', REH, r'^PASS R12 no coordinates and no per-query losses in the outputs ')
    for cid, kind, path, *rest in RES['CLAIMS_EVIDENCE']:
        getattr(c, {'output': 'out', 'line': 'line', 'sha': 'sha'}[kind])(cid, T5 / path, *rest)
    return c


for name, make in (('APPLY', apply), ('WALK', walk), ('EVIDENCE', evidence)):
    text, c = fill('DRAFT_%s.md' % name), make()
    note(c, text)
    c.write((Path(sys.argv[2]) if len(sys.argv) > 2 else HERE) / ('%s_MTR_NUPLAN_DEV_SCORING_0607_%s.md' % (name, S)), text)
