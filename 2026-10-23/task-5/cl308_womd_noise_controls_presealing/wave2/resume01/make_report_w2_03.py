# -*- coding: utf-8 -*-
"""Final report of CL308 wave 2 (CL477), second version, written as records/REPORT_CL308_WAVE2_DRAFT_r2.md.

Supersedes make_report_w2.py and make_report_w2_02.py (both kept unchanged; the first draft they wrote is kept too).
Why: the read-only cross-check wf_26bd07ab-d6e upheld 32 points in the first draft (2 wrong statements, 30 omissions or
cut quotes); CL640 lets this version be written under a new name.  Each point's handling is listed in the last section.
No agent was used for this version (the user asked for none).

The draft is checked by a read-only cross-check before it is copied, byte for byte, to ../REPORT_CL308_WAVE2.md.
Built from saved files only; no digest, number, time or quoted line is typed by hand (the Chinese sentences that join
them are prose).  Every value is computed and every check is made first, so a STOP leaves no file.  Then the three files
of the read-only mapping workflow (which only located source lines; none of its conclusions is used) are copied into
records/ and the draft is written, all as new files (exclusive create).
usage: make_report_w2_03.py MAP_WORKFLOW_OUTPUT MAP_JOURNAL MAP_WORKFLOW_SCRIPT XCHECK_OUTPUT
"""
import ast
import datetime
import hashlib
import json
import pathlib
import re
import sys

if len(sys.argv) != 5:
    sys.exit('usage')
W = pathlib.Path(__file__).resolve().parent.parent
C = W.parent
T5 = C.parent
R = W / 'records'
X = W / 'resume01'
MAPRUN = 'wf_e15b01a8-24f'
PARTS = ['N1_0', 'N1_1', 'N1_2', 'N1_3', 'N1b_0', 'N1b_1', 'N1b_2', 'N1b_3', 'N2_0', 'N2_1']

PLAN = C / 'wave2_plan' / 'WAVE2_RUN_PLAN.md'
PROP = C / 'wave2_plan' / 'proposed'
L475 = C / 'wave2_plan' / 'SHA256SUMS_CL475.txt'
DISP = T5 / 'cl477_cl308_wave2' / 'PROMPT_CL477_cl308_wave2_run.md'
RUL477 = T5 / 'cl477_cl308_wave2' / 'RULINGS_2026-11-22_0100_cl308_wave2.md'
PUSH58 = T5 / 'cl477_cl308_wave2' / 'PUSH58_DONE.md'
RULINGS = [
    ('CL478', T5 / 'cl478_cl308_wave1_gate' / 'GATE_CL308_WAVE1_FINAL_AND_WAVE2_START.md', '第一波最终回报与第二波第 1–4 步的闸门记录'),
    ('CL492', T5 / 'cl492_cl308_errata' / 'GATE_CL308_ERRATA_1540.md', '勘误闸门；核对纪律收紧'),
    ('补充 01', T5 / 'cl492_cl308_errata' / 'PROMPT_CL308_W2_SUPPLEMENT_01.md', '补充 01 派发'),
    ('补充 01 闸门', T5 / 'cl493_cl308_supp01_gate' / 'GATE_CL308_W2_SUPPLEMENT_01.md', '补充 01 闸门（第 8 项：计划第 7 行）'),
    ('补充 02', T5 / 'cl493_cl308_supp01_gate' / 'PROMPT_CL308_W2_SUPPLEMENT_02.md', '补充 02 派发'),
    ('CL539', T5 / 'cl539_rulings_0054' / 'RULING_CL308_W2_SIX_QUESTIONS.md', '六问裁定（暂停只用于封存前的分区核对不符；连接中断；最终报告要写明的项）'),
    ('CL541', T5 / 'cl541_cl308_hold_script' / 'RULING_CL308_W2_HOLD_SCRIPT_APPROVED.md', '按住脚本获批；dev33 release.py 的比对两份都写'),
    ('CL552', T5 / 'cl552_cl308_outage_0209' / 'RULING_CL308_OUTAGE_0209_ACKNOWLEDGED.md', '02:09 中断记下；以后同样处理，不必停'),
    ('CL557', T5 / 'cl557_cl308_seal_check_prep' / 'RULING_CL308_SEAL_CHECK_PREP_ACKNOWLEDGED.md', '封存核对准备认可；08 报告逐项给观察值与预期'),
    ('CL566', T5 / 'cl566_cl308_n1b0_acknowledged' / 'RULING_CL308_N1B0_ACKNOWLEDGED.md', 'N1b_0 记下；剩余分区只用存好的复核脚本'),
    ('CL571', T5 / 'cl571_cl308_n1b1_and_draft_edits' / 'RULING_CL308_N1B1_AND_DRAFT_EDITS.md', 'N1b_1 记下；草稿原地修改的界线'),
    ('CL600', T5 / 'cl600_cl308_n1b3_acknowledged' / 'RULING_CL308_N1B3_ACKNOWLEDGED.md', 'N1b_3 记下；快照不算读数；N2 两个分区补充从简'),
]
R1415 = T5 / 'cl131_post_seed2_tools' / 'phase_b' / 'ssh_log' / '1415_10.4.42.241' / 'stdout.txt'
RAWA = R / 'review_w2a_close' / 'RAW.txt'
SEALD = R / 'review_seal_20261008_20261123_230034'
SEALRAW = SEALD / 'RAW.txt'
SEALREC = R / 'STATUS_W2_SEAL_20261008.md'
SEALCHK = R / 'SEAL_20261008_CHECK_03_OUTPUT.txt'
SEALVAL = R / 'SEAL_20261008_VALUES_OUTPUT.txt'
SEALCMP = R / 'SEAL_20261008_VALUES_COMPARE_OUTPUT.txt'
VAL07 = R / 'SEAL_REHEARSAL_20261007_VALUES_OUTPUT.txt'


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def text(p):
    return pathlib.Path(p).read_text(encoding='utf-8', errors='replace').replace('\r', '')


def rel(p):
    p = pathlib.Path(p).resolve()
    if C in p.parents:
        return p.relative_to(C).as_posix()
    return p.relative_to(T5).as_posix()


def ref(p):
    return '`%s`（`%s`）' % (rel(p), sha(p))


def lines(p, pattern):
    return [x for x in text(p).split('\n') if re.search(pattern, x)]


def one(p, pattern):
    m = lines(p, pattern)
    if len(m) != 1:
        sys.exit('STOP: %s: %d lines match %r' % (pathlib.Path(p).name, len(m), pattern))
    return m[0]


def lineno(p, pattern):
    m = [i for i, x in enumerate(text(p).split('\n'), 1) if re.search(pattern, x)]
    if len(m) != 1:
        sys.exit('STOP: %s: %d lines match %r' % (pathlib.Path(p).name, len(m), pattern))
    return m[0]


def cell(s, n=None):
    s = str(s).replace('\n', ' ').replace('|', '\\|')
    return s if n is None or len(s) <= n else s[:n] + '…'


def sums(p):
    out = {}
    for x in text(p).split('\n'):
        m = re.match(r'^([0-9a-f]{64}) [ *](.+)$', x)
        if m:
            out[m.group(2)] = m.group(1)
    return out


def parse_t(s):
    m = re.match(r'^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)(?:[.,](\d+))?\+08:?00$', s)
    if not m:
        sys.exit('STOP: time %r' % s)
    return datetime.datetime.fromisoformat(m.group(1)) + \
        datetime.timedelta(microseconds=int((m.group(2) or '0')[:6].ljust(6, '0')))


def show_t(t):
    return t.strftime('%m-%d %H:%M:%S')


def dur(a, b):
    s = (b - a).total_seconds()
    h, rest = divmod(int(round(s)), 3600)
    return '%d h %02d min（%.1f min）' % (h, rest // 60, s / 60) if h else '%.1f min' % (s / 60)


def section(p, head, nxt):
    t = text(p).split('\n')
    i = [k for k, x in enumerate(t) if x.startswith(head)]
    if len(i) != 1:
        sys.exit('STOP: %s: section %r found %d times' % (pathlib.Path(p).name, head, len(i)))
    out = []
    for x in t[i[0] + 1:]:
        if x.startswith(nxt):
            break
        out.append(x)
    return out


def literal(path, name):
    tree = ast.parse(text(path))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets):
            return ast.literal_eval(node.value)
    sys.exit('STOP: %s not assigned in %s' % (name, path.name))


def doc_para(p):
    body = text(p).split('"""')[1].split('\n')
    keep = []
    for x in body:
        if x.startswith('usage:'):
            break
        keep.append(x.strip())
    return ' '.join(x for x in keep if x)


# ================= 2 stage times
def stage_pair(p, name, prefix='STAGE'):
    a = re.match(r'^%s (\S+) %s start ' % (prefix, re.escape(name)), one(p, r'^%s \S+ %s start ' % (prefix, re.escape(name))))
    b = re.match(r'^%s (\S+) %s end rc=(\d+)$' % (prefix, re.escape(name)), one(p, r'^%s \S+ %s end rc=' % (prefix, re.escape(name))))
    return parse_t(a.group(1)), parse_t(b.group(1)), b.group(2), p


rows = []
w2a_start = parse_t(re.match(r'^CHAIN (\S+) ', one(RAWA, r'^CHAIN \S+ chain start \S+/plan_W2A\.txt ')).group(1))
w2a_done = parse_t(re.match(r'^CHAIN (\S+) ', one(RAWA, r'^CHAIN \S+ chain done \S+/plan_W2A\.txt$')).group(1))
roster_h5 = re.search(r'"time": "([^"]+)"', one(RAWA, r'^H5 \{"argv": \["roster"\]')).group(1)
k = stage_pair(R / 'review_k_w2' / 'S80_RAW.txt', 'k_w2')
pz = stage_pair(R / 'review_pseudo_w2' / 'RAW.txt', 'pseudo_w2')
rr = stage_pair(R / 'review_r_20261008' / 'RAW.txt', 'r_20261008')
vv = stage_pair(RAWA, 'v_20261008', 'STAGE_v_20261008')
pin = stage_pair(RAWA, 'pin_w2', 'STAGE_pin_w2')
pinc = stage_pair(RAWA, 'pincheck_w2', 'STAGE_pincheck_w2')
cond_line = one(RAWA, r'^CHAIN \S+ CL477 step 5 condition met')
cond_t = parse_t(cond_line.split()[1])
dec = json.loads(text(R / 'review_w2a_close' / 'DECISION.json'))
w2b_line = one(RAWA, r'^CHAIN \S+ chain start \S+/plan_W2B\.txt ')
w2b_start = parse_t(w2b_line.split()[1])
w2b_plan = w2b_line.split()[-1]
if dec['plan_sha256'] != w2b_plan or dec['decision'] != 'START':
    sys.exit('STOP: decision and W2B plan digest differ')
arm_t = parse_t(lines(R / 'LAUNCHER_ARM_OUTPUT.txt', r'^\d{4}-\d\d-\d\dT')[0])
pos = []
for P in PARTS:
    pos.append((P,) + stage_pair(R / ('review_pos_20261008_%s' % P) / 'RAW.txt', 'pos_20261008_' + P))
seal = stage_pair(SEALRAW, 'seal_20261008')
acc = stage_pair(SEALRAW, 'accept_20261008')
ended = json.loads(one(SEALRAW, r'^ENDED ').split(' ', 1)[1])
chain_w2b = one(SEALRAW, r'^CHAIN_W2B ')
ended_t = parse_t(ended['time'])
rcs = [k[2], pz[2], rr[2], vv[2], pin[2], pinc[2], seal[2], acc[2]] + [x[3] for x in pos]
if any(x != '0' for x in rcs) or ended['rc'] != 0 or ended['stops'] or chain_w2b != 'CHAIN_W2B 1 1 0':
    sys.exit('STOP: a stage rc, the chain end or CHAIN_W2B is not clean')

# ================= 3 archive and deployment
S1, S2, S5 = R / 'STATUS_W2_STEP1_ARCHIVE.md', R / 'STATUS_W2_STEP2_DEPLOY.md', R / 'STATUS_W2_STEP5_PUSH58.md'
ARCH = R / 'ARCHIVE_WAVE1.json'
arch = json.loads(text(ARCH))
if not arch['all_equal'] or not arch['code_wave1_equals_wave1_pin'] or any(not e['equal'] for e in arch['gates_wave1']):
    sys.exit('STOP: archive record not all equal')
if re.search(r'`(034c[0-9a-f]{60})`', text(S1)).group(1) != sha(ARCH):
    sys.exit('STOP: archive record digest differs from step 1 record')
MAN = R / 'manifest_w2.sha256'
man = sums(MAN)
if re.search(r'`(069c[0-9a-f]{60})`', text(S2)).group(1) != sha(MAN):
    sys.exit('STOP: manifest digest differs from step 2 record')
DEV = R / 'DEVIATION_WAVE2.md'
if re.search(r'`(06e8[0-9a-f]{60})`', text(S2)).group(1) != sha(DEV):
    sys.exit('STOP: deviation digest differs from step 2 record')
for f in ('cl308_common.py', 'cl308_config.json', 'sandbox.sh'):
    if sha(PROP / f) != man.get(f):
        sys.exit('STOP: proposed %s differs from the deployed manifest' % f)
dev_heads = [x for x in text(DEV).split('\n') if x.startswith('#')]
ERR, ERRA = R / 'ERRATA_CL308_RECORDS_2026-11-22.md', R / 'ERRATA_CL308_ADDENDUM_01.md'
plan_sha = sha(PLAN)
dev_plan = re.search(r'`(0dfcb4ea[0-9a-f]{56})`', text(DEV)).group(1)
if dev_plan == plan_sha:
    sys.exit('STOP: the deviation record now names the right plan digest; the errata line below would be wrong')
if dev_plan not in text(ERR) or plan_sha not in text(ERR):
    sys.exit('STOP: the errata does not name both digests')
w2notes = re.findall(r'`(ctl/w2_notes/\S+\.diff)`（`([0-9a-f]{8})…`）', text(S2))
prop_diffs = sorted((p, d) for p, d in sums(L475).items() if p.startswith('proposed/') and p.endswith('.diff'))
ssh_steps = sorted(set(re.findall(r'#(\d{4})', text(S1) + text(S2))))
ssh_archive = re.search(r'\*\*归档\*\*（#(\d+)', one(S1, r'\*\*归档\*\*（#\d+')).group(1)
ssh_deploy = re.search(r'ssh_log #(\d+)', one(S2, r'ssh_log #\d+')).group(1)

# ================= 4 gates
roster_lines = [x for x in text(R1415).split('\n')[2:] if x and x != '=== end']
if 'passed True failures {} fail_samples []' not in roster_lines or not any('"20261008"' in x for x in roster_lines):
    sys.exit('STOP: ROSTER reading')
CHK = {'K': R / 'K_REVIEW_CHECK_OUTPUT.txt', '伪真值': R / 'PSEUDO_REVIEW_CHECK_OUTPUT.txt', 'R': R / 'R_REVIEW_CHECK_OUTPUT.txt',
       'V、钉、钉核对（W2A 收尾）': R / 'W2A_CLOSE_REVIEW_CHECK_OUTPUT.txt', '绑定（23 日 00:48）': R / 'BINDING_NOW_CHECK_OUTPUT.txt'}
chk_rows = []
for name, p in CHK.items():
    summ = one(p, r'^checks \d+, different \d+$')
    if not summ.endswith(', different 0') or one(p, r'^===== end rc ').split()[3] != '0':
        sys.exit('STOP: %s not clean' % p.name)
    extra = lines(p, r'^(values: |partitions \d|seeds \d|ROSTER reference|pin gate_receipts names)')
    chk_rows.append((name, p, summ, extra, one(p, r'^not compared: ')))
recs = dict((x.split()[1], x.split()[2:]) for x in lines(SEALRAW, r'^REC '))
local = [('GATE_K.json', R / 'review_k_w2' / 'GATE_K.json'), ('GATE_PSEUDOTRUTH.json', R / 'review_pseudo_w2' / 'GATE_PSEUDOTRUTH.json'),
         ('GATE_R_20261008.json', R / 'review_r_20261008' / 'GATE_R_20261008.json'),
         ('GATE_V_20261008.json', R / 'review_w2a_close' / 'GATE_V_20261008.json'), ('CODE_PIN.json', R / 'review_w2a_close' / 'CODE_PIN.json')]
for name, p in local:
    if recs[name][0] != sha(p):
        sys.exit('STOP: local %s differs from 241' % name)
pseudo_status = one(R / 'review_pseudo_w2' / 'GATE_PSEUDOTRUTH.json', r'"status": ')
pin_names = sorted(json.loads(text(R / 'review_w2a_close' / 'CODE_PIN.json'))['gate_receipts'])

# ================= 5 partitions and seal
prow = []
for P in PARTS:
    c = R / ('PARTITION_REVIEW_%s_CHECK_OUTPUT.txt' % P)
    summ = one(c, r'^checks \d+, different \d+$')
    m = re.match(r'^values: stage (\S+) to (\S+), ([\d.]+) min;', one(c, r'^values: stage '))
    ticks = re.match(r'^PASS guard: (\d+) ticks', one(c, r'^PASS guard: \d+ ticks in the interval')).group(1)
    free = re.search(r'"free_mib": (\d+)', one(c, r'^admission extract, shown: ')).group(1)
    unchecked = one(c, r'^PASS guard: no unchecked tick since arming')
    if summ != 'checks 59, different 0' or one(c, r'^===== end rc ').split()[3] != '0':
        sys.exit('STOP: partition %s check not clean' % P)
    hr = R / ('STATUS_W2_GPU0_HEADROOM_%s.md' % P)
    low = re.match(r'^- 最低一次：(\S+?)，空闲 (\d+)，距要求 ([+-]\d+)；', one(hr, r'^- 最低一次：')).groups() if hr.exists() else None
    st = R / ('STATUS_W2_PARTITION_%s_r2.md' % P)
    st = st if st.exists() else R / ('STATUS_W2_PARTITION_%s.md' % P)
    lst = R / ('SHA256SUMS_CL308_W2_PARTITION_%s.txt' % P)
    prow.append((P, m.group(1), m.group(2), m.group(3), summ, ticks, free, low, c, st, lst, unchecked))
seal_summary = [one(SEALCHK, r'^checks \d+, different \d+$'), one(SEALCHK, r'^self-test mutations '),
                one(SEALCMP, r'^compared lines '), one(SEALCMP, r'^(SAME|DIFFERENT)$')]
if seal_summary[0] != 'checks 67, different 0' or seal_summary[3] != 'SAME' or not seal_summary[1].endswith('missed 0 []'):
    sys.exit('STOP: seal check summary')
seal_values = one(SEALCHK, r'^values: seal ')
seal_notcmp = one(SEALCHK, r'^not compared: ')
vt = text(SEALVAL)
n_first = len(re.findall(r'^\s+TAG first run of this branch', vt, re.M))
n_flip = len(re.findall(r'^\s+TAG expected value differs from the rehearsal', vt, re.M))
seal_res = one(SEALRAW, r'^SEAL_LOG_RESULT ')
acc_res = one(SEALRAW, r'^ACCEPT_LOG_RESULT ')

# ================= 6 reader configuration (plan 3.5, option two)
COMMON = PROP / 'cl308_common.py'
T = literal(COMMON, 'T')
LEDGER = literal(COMMON, 'LEDGER_SHA')['20261008']
ledger_dir = re.search(r'`(/mnt/evo/\S+?ledger_20261008)`', one(PLAN, r"ledgers\['20261008'\]")).group(1)
plan35 = section(PLAN, '### 3.5 ', '---')
af = dict((e['file'], e['archived_sha256']) for e in arch['gates_wave1'])
for g in ('GATE_P.json', 'GATE_T.json', 'GATE_U.json'):
    if af[g] != recs[g][0]:
        sys.exit('STOP: %s in gates_wave1 differs from gates/' % g)
W1G, W2G = T + '/work/gates_wave1', T + '/work/gates'
cfg = [
    ('第一波', 'gates_dir', W1G + '/', '逐文件见第 3 节 ARCHIVE 表（23 份）'),
    ('第一波', 'code_pin', W1G + '/CODE_PIN.json', af['CODE_PIN.json']),
    ('第一波', 'identity_map', W1G + '/IDENTITY_MAP.jsonl', af['IDENTITY_MAP.jsonl']),
    ('第一波', 'guard_change', W1G + '/GUARD_CHANGE_RECORD.json', af['GUARD_CHANGE_RECORD.json']),
] + [('第一波', k_, W1G + '/code_wave1/' + f, arch['code_wave1'][f]) for k_, f in
     (('common_py', 'cl308_common.py'), ('config_json', 'cl308_config.json'), ('sandbox_sh', 'sandbox.sh'))] + [
    ('第一波', 'data_dir', T + '/work/data/', '06 的清单 `%s`，07 的清单 `%s`' % (af['SEED_MANIFEST_20261006.jsonl'], af['SEED_MANIFEST_20261007.jsonl'])),
    ('第二波', 'gates_dir', W2G + '/', '逐文件见本节末表（封存时 241 上 %d 份）与第 3 节“留在 gates”的 %d 份' % (len(recs), len(arch['remaining_in_gates']))),
    ('第二波', 'data_dir', T + '/work/data/', '08 的清单 `%s`' % recs['SEED_MANIFEST_20261008.jsonl'][0]),
    ('第二波', 'code_pin', W2G + '/CODE_PIN.json', recs['CODE_PIN.json'][0]),
    ('第二波', 'identity_map', W2G + '/IDENTITY_MAP.jsonl', recs['IDENTITY_MAP.jsonl'][0]),
] + [('第二波', k_, T + '/code/' + f, man[f]) for k_, f in
     (('common_py', 'cl308_common.py'), ('config_json', 'cl308_config.json'), ('sandbox_sh', 'sandbox.sh'))] + [
    ('第二波', 'deviation', T + '/work/DEVIATION_WAVE2.md', sha(DEV)),
    ('20261008 noise_gates', 'ROSTER（方案二：第二波）', W2G + '/GATE_ROSTER.json', recs['GATE_ROSTER.json'][0]),
] + [('20261008 noise_gates', g + '（第一波）', W1G + '/GATE_%s.json' % g, af['GATE_%s.json' % g]) for g in ('P', 'T', 'U')] + [
    ('20261008 noise_gates', 'K', W2G + '/GATE_K.json', recs['GATE_K.json'][0]),
    ('20261008 noise_gates', '伪真值', W2G + '/GATE_PSEUDOTRUTH.json', recs['GATE_PSEUDOTRUTH.json'][0]),
    ('20261008 noise_gates', 'R', W2G + '/GATE_R_20261008.json', recs['GATE_R_20261008.json'][0]),
    ('20261008 noise_gates', 'V', W2G + '/GATE_V_20261008.json', recs['GATE_V_20261008.json'][0]),
    ('20261008 noise_gates', '封存', W2G + '/SEED_SEAL_20261008.json', recs['SEED_SEAL_20261008.json'][0]),
    ('20261008 noise_gates', '验收（计划 3.5 未列，供参考）', W2G + '/ACCEPT_20261008.json', recs['ACCEPT_20261008.json'][0]),
    ('20261008 noise_gates', '钉住记录', W2G + '/CODE_PIN.json', recs['CODE_PIN.json'][0]),
    ('20261008 noise_gates', 'guard_change（第一波）', W1G + '/GUARD_CHANGE_RECORD.json', af['GUARD_CHANGE_RECORD.json']),
] + [("ledgers['20261008']", k_, ledger_dir + '/' + f, LEDGER[f]) for k_, f in
     (('header', 'HEADER.json'), ('index', 'INDEX.json'), ('identities', 'ACTION_IDENTITIES.jsonl'))]
bind_raw = R / 'review_binding_now' / 'RAW.txt'
bind_req = R / 'review_binding_now' / 'REQUEST.sh'
bind_label = one(bind_req, r'h "code_wave1/\$n" "\$W/gates_wave1/code_wave1/\$n"')

# ================= 7 delivered lists
DL = sorted(R.glob('SHA256SUMS_CL308_W2_*.txt'))

# ================= 8 events and rulings
OUT, CON = R / 'STATUS_W2_OUTAGE_20261123_0209.md', R / 'STATUS_W2_CONNECTION_20261123_0947_r2.md'
CL566R, N21A, N1B1A = R / 'STATUS_W2_CL566_REVIEW_SCRIPT.md', R / 'STATUS_W2_PARTITION_N2_1_ADDENDUM.md', R / 'STATUS_W2_PARTITION_N1b_1_ADDENDUM.md'
slip = one(CON, r'fetch_partition\.py 20261008 N1b 0')
hold_line = one(R / 'STATUS_W2_RULING541.md', r'没有发送、没有使用')
calls = [json.loads(x) for x in text(R / 'ssh_calls.jsonl').split('\n') if x.strip()]
w1log = C / 'wave1' / 'records' / 'ssh_calls.jsonl'
w1calls = [json.loads(x) for x in text(w1log).split('\n') if x.strip()]
sealed = R / 'ssh_calls_wave1_as_sealed.jsonl'
n_sealed = sum(1 for x in text(sealed).split('\n') if x.strip())
if text(w1log).split('\n')[:n_sealed] != text(sealed).split('\n')[:n_sealed]:
    sys.exit('STOP: the wave-1 log does not start with the sealed copy')
w1after = w1calls[n_sealed:]
allw2 = w1after + calls
s87 = [c for c in allw2 if 's87' in c['script']]
bad = [c for c in allw2 if str(c['rc']) != '0']
unchecked10 = [r_[11] for r_ in prow]

# ================= 9 own-tool cases (note 02 B)
NOTE02 = R / 'STATUS_W2_NOTE02_ADOPTION_AND_AUDIT.md'
SUB = R / 'SUBMISSION_W2_HOLD_SCRIPT.md'
PREP = R / 'STATUS_W2_SEAL_CHECK_PREP.md'
cases = [
    ('NOTE02', one(NOTE02, r'^- `scan_agent_calls\.py` 首次运行'), NOTE02),
    ('NOTE02', one(NOTE02, r'^- 第二例：'), NOTE02),
    ('SUB', one(SUB, r'说明 02 B 节第三例'), SUB),
    ('CP02', doc_para(X / 'check_partition_02.py'), X / 'check_partition_02.py'),
    ('PREP', one(PREP, r'^\*\*案例 5'), PREP),
    ('PREP', one(PREP, r'^\*\*案例 6'), PREP),
    ('N1B3', doc_para(X / 'make_addendum_n1b_3_02.py'), X / 'make_addendum_n1b_3_02.py'),
    ('WRAP', one(R / 'STATUS_W2_PARTITION_N1b_3_ADDENDUM.md', r'运行输出部分：'), R / 'STATUS_W2_PARTITION_N1b_3_ADDENDUM.md'),
    ('R2', doc_para(X / 'make_report_w2_02.py'), X / 'make_report_w2_02.py'),
]
reh = [(R / ('PARTITION_REHEARSAL_20261006_%s_CHECK_OUTPUT.txt' % p), R / ('PARTITION_REHEARSAL_20261006_%s_CHECK_RERUN_OUTPUT.txt' % p))
       for p in ('N1_0', 'N2_1')]
reh_lines = [(a, one(a, r'^===== end rc '), b, one(b, r'^checks \d+, different \d+$')) for a, b in reh]
n1b3_stop = one(R / 'ADDENDUM_N1b_3_MAKE_OUTPUT.txt', r'^STOP: ')
cl600_own = one(RULINGS[-1][1], r'你自己修的两处')
draft_sec = one(N1B1A, r'^## 3 起稿时原地改过')

# ================= 10 corrections
det07 = [x.strip()[7:] for x in lines(VAL07, r'^\s+DETAIL ')]
det07_places = []
for x in det07:
    key = x.split()[0]
    if key not in det07_places:
        det07_places.append(key)
recv = R / 'STATUS_W2_CL557_RECEIVED.md'
recv_sentence = one(recv, r'DETAIL 只走到')
seal5 = one(SEALREC, r'DETAIL 出现在 5 处')
n21_sent = one(N21A, r'列出的本会话新建的发送文件')
n1b2_cov = one(R / 'STATUS_W2_PARTITION_N1b_2_ADDENDUM.md', r'^比对的是 ')
add_lists = [('records/ARCHIVE_WAVE1.json 等五份', R / 'SHA256SUMS_CL308_W2_PARTITION_N1b_2.txt', 'records/manifest_w2.sha256'),
             ('resume01/scan_commands_since.py', R / 'SHA256SUMS_CL308_W2_PARTITION_N1b_3.txt', 'resume01/scan_commands_since.py'),
             ('records/review_r_20261008/GATE_R_20261008.json', R / 'SHA256SUMS_CL308_W2_SEAL_20261008.txt',
              'records/review_r_20261008/GATE_R_20261008.json')]
for _, lp, item in add_lists:
    if item not in sums(lp):
        sys.exit('STOP: %s not in %s' % (item, lp.name))
note02_count = one(R / 'STATUS_W2_NOTE02_ADOPTION_AND_AUDIT_ADDENDUM_01.md', r'第六节标题写')

# ================= 11 not checked
binding_notcmp = one(R / 'BINDING_NOW_CHECK_OUTPUT.txt', r'^not compared: ')
part_notcmp = one(R / 'PARTITION_REVIEW_N2_1_CHECK_OUTPUT.txt', r'^not compared: ')
cl417 = [one(R / 'STATUS_W2_SUPPLEMENT_01.md', r'^- CL417 的匹配式'), one(R / 'STATUS_W2_SUPPLEMENT_01.md', r'^- CL417 若在一个分区运行中途')]
seal_open = section(SEALREC, '## 6 未核', '## ')
rel541 = [x for x in section(R / 'STATUS_W2_RULING541.md', '## 二、问题 6 重做', '## ') if x.strip()]
cl539_line = one(RULINGS[5][1], r'你的绑定核对没比的三样')
cl541_dev33 = one(RULINGS[6][1], r'两份都写上')
cl541_list = one(RULINGS[6][1], r'最终报告里照你写的列出没核的')
cl541_tools = one(RULINGS[6][1], r'你自己处理的两例工具问题')

# ================= 12 notes to include verbatim
N7, NS = R / 'REPORT_NOTE_PLAN_LINE7.md', R / 'REPORT_NOTE_SEALED_SSH_LOG.md'


def note_body(p):
    t = text(p).split('\n')
    i = [k for k, x in enumerate(t) if x.startswith('写于 ')]
    if len(i) != 1:
        sys.exit('STOP: %s' % p.name)
    return [x for x in t[i[0] + 1:] if x.strip()]


gate8 = one(RULINGS[3][1], r'^\| 8 \|')
gate8_ask = one(RULINGS[3][1], r'里写一行说明，依据用本把关记录的第 8 项')

# ================= 14 scans and agent scans
CS, BS = R / 'COMMAND_SCAN_REPORT_W2_OUTPUT.txt', R / 'COMMAND_SCAN_REPORT_W2_BODIES_OUTPUT.txt'
for p in (CS, BS):
    if one(p, r'^===== end rc ').split()[3] != '0':
        sys.exit('STOP: %s rc' % p.name)
cs_flag = [x for x in text(CS).split('## 1 ', 1)[1].split('## 2 ', 1)[0].split('\n')[1:] if re.match(r'^\d{4}-\d\d-\d\dT\S+Z [A-Z+]+ \| ', x)]
cs_w = [x for x in text(CS).split('## 3 ', 1)[1].split('## 4 ', 1)[0].split('\n')[1:] if x.strip()]
AG = sorted(R.glob('AGENT_SCAN_*OUTPUT.txt'))
ag_rows = []
for p in AG:
    tl = lines(p, r'^transcripts \d+ calls ')
    ag_rows.append((p, tl[-1] if tl else '（无 transcripts 行）'))
wf_src, jn_src, js_src = (pathlib.Path(a) for a in sys.argv[1:4])
if MAPRUN not in js_src.name or jn_src.parent.name != MAPRUN:
    sys.exit('STOP: the mapping workflow files are not those of %s' % MAPRUN)
d = json.loads(text(wf_src))
if 'RULE13' not in text(js_src) or '检索只在点名的范围内做。' not in text(js_src):
    sys.exit('STOP: the mapping workflow script does not carry rule 13')
n_jres = sum(1 for x in text(jn_src).split('\n') if x.strip() and json.loads(x).get('type') == 'result')
if n_jres != d['agentCount']:
    sys.exit('STOP: journal results %d, agents %d' % (n_jres, d['agentCount']))
AGM = R / 'AGENT_SCAN_REPORT_MAP_OUTPUT.txt'
agm_line = one(AGM, r'^transcripts \d+ calls ')
if not agm_line.endswith(' outside 0'):
    sys.exit('STOP: the mapping agent scan is not clean')

# ================= r2 additions (all read from saved files)
xc_src = pathlib.Path(sys.argv[4])
XCC = R / 'REPORT_W2_XCHECK_WORKFLOW_RESULT.json'
if sha(xc_src) != sha(XCC):
    sys.exit('STOP: the cross-check output differs from its saved copy')
xc = json.loads(text(XCC))
upheld = [(Lx['lens'], v['id'], v['finding']['severity'], v['finding']['claim']) for Lx in xc['result'] for v in Lx['verdicts']
          if v['verdict'] and v['verdict']['real']]
if len(upheld) != 32:
    sys.exit('STOP: upheld points %d' % len(upheld))
deploy_lines = [x for x in text(S2).split('\n') if x.startswith('- ')]
ro_line = one(S1, r'复制后整个目录设为只读')
bind_d = dict(re.findall(r'^D (\S+) (\S+)$', text(bind_raw), re.M))
gw1 = dict(('gates_wave1/' + e['file'], e['archived_sha256']) for e in arch['gates_wave1'])
gw1.update(('code_wave1/' + k_, v) for k_, v in arch['code_wave1'].items())
if [k_ for k_, v in gw1.items() if bind_d.get(k_) != v]:
    sys.exit('STOP: gates_wave1 at the binding reading differs from the archive')
bind_ssh = one(bind_raw, r'^\[ssh_log\] #\d+ ')
bind_when = one(bind_raw, r'^\[run_ssh\] before ')
RCHK = R / 'R_REVIEW_CHECK_OUTPUT.txt'
r_inv = lines(RCHK, r'^PASS (max at or below R_FAIL_M|investigation)')
r_inv_json = one(RCHK, r'^investigation \{')
w2a_roster = one(X / 'check_w2a_close.py', r"receipts\['ROSTER'\] = ")
roster_call = [c for c in w1after if c['ssh_log_n'] == 1415]
if len(roster_call) != 1 or roster_call[0]['script'] != 's66_w2_roster_check.sh':
    sys.exit('STOP: reading 1415 not found once in the wave-1 log')
h5_part = [(P, one(R / ('PARTITION_REVIEW_%s_CHECK_OUTPUT.txt' % P), r'^PASS all H5GUARD lines zero')) for P in PARTS]
st_seal = text(SEALCHK).split('\n')
h5_seal = [x for x in st_seal[:st_seal.index(seal_summary[0]) + 1] if 'H5GUARD' in x]
h5_all = one(SEALRAW, r'^H5_ALL ')
WF = R / 'watch_w2b' / 'W2B_WATCH_20261123_230014.txt'
w_h5 = one(WF, r'^home_avail ')
raws = sorted(R.glob('review_*/RAW.txt')) + [R / 'review_k_w2' / 'S80_RAW.txt']
raw_bytes = sum(p.stat().st_size for p in raws)
rc255 = []
for c in bad:
    n = c['ssh_log_n']
    hit = [x for x in text(OUT).split('\n') if ('| #%d |' % n) in x] + [x for x in text(CON).split('\n') if ('#%d ' % n) in x]
    if hit:
        rc255.append((c, hit[0].strip(), OUT if ('| #%d |' % n) in hit[0] else CON))
    else:
        se = T5 / 'cl131_post_seed2_tools' / 'phase_b' / 'ssh_log' / ('%d_10.4.42.241' % n) / 'stderr.txt'
        rc255.append((c, text(se).strip().split('\n')[0], se))
G01, P02 = RULINGS[3][1], RULINGS[4][1]
gate_dec = [one(G01, r'^\*\*1\. 启动器'), one(G01, r'^\*\*2\. 第 6 节第 1 项'), one(G01, r'^- 推理：删除前 20 秒'),
            one(G01, r'^\*\*4\. 第 6 节第 3 项'), one(P02, r'^1\. \*\*删除'), one(P02, r'^3\. \*\*换来源重跑')]
perm = one(NOTE02, r'用户在 00:19 的消息里准许')
cl557_rul = one(recv, r'SubagentHandback` 不登记')
CL640 = T5 / 'cl640_cl308_rule13_2346' / 'RULING_CL308_W2_RULE13_2346.md'
cl640_l = [one(CL640, r'^1\. \*\*不另行登记'), one(CL640, r'^2\. \*\*继续写报告的下一版')]
R13 = R / 'STATUS_W2_RULE13_OVERSTEP_20261123_2346.md'
R13L = R / 'SHA256SUMS_CL308_W2_RULE13_2346.txt'

cp02_doc = doc_para(X / 'check_partition_02.py')
n1b3_doc = doc_para(X / 'make_addendum_n1b_3_02.py')
wrap_case = one(R / 'STATUS_W2_PARTITION_N1b_3_ADDENDUM.md', r'运行输出部分：')
note02_rerun = one(NOTE02, r'只再跑一次')
recv_full = one(recv, r'DETAIL 只走到').strip('- ')
n21_full = n21_sent.strip('- ')
gate8_full = gate8


def scan_sec(p, a, b):
    out, on = [], False
    for x in text(p).split('\n'):
        if x.startswith(a):
            on = True
            continue
        if on and x.startswith(b):
            break
        if on:
            out.append(x)
    return out


SCANS = [(R / 'COMMAND_SCAN_REPORT_W2_OUTPUT.txt', R / 'COMMAND_SCAN_REPORT_W2_BODIES_OUTPUT.txt'),
         (R / 'COMMAND_SCAN_RULE13_2346_OUTPUT.txt', R / 'COMMAND_SCAN_RULE13_2346_BODIES_OUTPUT.txt'),
         (R / 'COMMAND_SCAN_REPORT_W2_R2_OUTPUT.txt', R / 'COMMAND_SCAN_REPORT_W2_R2_BODIES_OUTPUT.txt')]
scan_rows = []
for cp_, bp_ in SCANS:
    for p in (cp_, bp_):
        if one(p, r'^===== end rc ').split()[3] != '0':
            sys.exit('STOP: %s rc' % p.name)
    f1 = [x for x in scan_sec(cp_, '## 1 ', '## 2 ') if re.match(r'^\d{4}-\d\d-\d\dT\S+Z [A-Z+]+ \| ', x)]
    w3 = [x for x in scan_sec(cp_, '## 3 ', '## 4 ') if x.strip()]
    bfiles = [x[2:] for x in text(bp_).split('\n') if x.startswith('# ')]
    scan_rows.append((cp_, bp_, one(cp_, r'^window '), one(cp_, r'^## counts '), f1, w3, bfiles,
                      one(bp_, r'^files \d+, flagged lines \d+$'), one(bp_, r'^not covered: ')))
AG = sorted(p for p in R.glob('*AGENT_SCAN*OUTPUT.txt'))
ag_rows = []
for p in AG:
    m_ = re.findall(r'(?:allowed files \d+ )?transcripts \d+ calls .* outside \d+', text(p))
    ag_rows.append((p, m_[-1] if m_ else '（本文件不是汇总扫描，是诊断或比较输出）'))
LISTS = sorted(R.glob('SHA256SUMS_CL308_W2_*.txt'))
E, N = 'events-tools-corrections-', 'not-checked-notes-ssh-'
FIX = {
    'archive-deploy-2': '第 3 节加入第 2 步状态记录的部署核对与处理原句。',
    'archive-deploy-3': '第 3 节加入“设为只读”原句，并比较 00:48 绑定读数与归档值（相同）；其后未核。',
    'gates-1': '第 4 节写明代码块是该文件第 3 行到结束标记之前，第 1、2 行未列。',
    'gates-2': '第 4 节写明保存的脚本只用了这份读数的哪几行，ROSTER 的通过与逐种子行没有脚本比较。',
    'gates-3': '第 4 节加入 R 调查分支的原样行与验收回执摘要。',
    'partitions-seal-1': '第 5 节改写分区复核方式的说明，按十份核对输出的第一行与 CL557、CL566。',
    'partitions-seal-2': '第 5 节表前写明“距要求”是空闲加本任务进程减 8192 的推断值。',
    'reader-config-2': '第 6 节改指本节末新加的 241 读数表，并加验收一行。',
    E + '1': '第 10 节第 2 条引全句，写明前半句对、后半句错。',
    E + '2': '第 9 节加入扫描包装脚本补入清单一例。',
    E + '3': '第 9 节加入 CL557 对第 5、6 例的裁定原句。',
    E + '4': '第 9 节第 4、7 例改为整段说明，不截断。',
    E + '5': '第 10 节第 3 条引全句。',
    N + '1': '第 15 节改正：#1415 是第一波日志追加部分的一行。',
    N + '2': '第 16 节按行首识别节标题，不再被命令里的文字截断。',
    N + '3': '第 15 节改写为编号最小与最大，注明行序不全递增。',
    N + '4': '第 14 节引第 8 项全文。',
    N + '5': '第 13 节把封存记录第 6 节作为引文，注明节号指那份记录。',
    N + '6': '第 16 节列三个扫描窗、扫过的文件与“未覆盖”一行，并写明本版生成脚本的运行在窗后、随交付另扫。',
    N + '7': '第 16 节的表按汇总行取结果，列全部扫描，并说明三份 outside 不为 0 的来由。',
    'obligations-1': '新第 11 节汇总，原样列补充 01 闸门的决定（含删除记为违规）。',
    'obligations-2': '新第 11 节列闸门第 4 项与补充 02 的结论。',
    'obligations-3': '新第 11 节为偏离与违规的汇总。',
    'obligations-4': '新第 12 节写取回本机的内容与大小，真值没有读取步骤。',
    'obligations-5': '新第 12 节列全部 H5GUARD 计数行。',
    'obligations-6': '第 4、6 节加入验收回执摘要。',
    'obligations-8': '第 9 节加入 CL557 裁定原句。',
    'obligations-11': '第 9 节补第 1、7 例的结果，整段说明不截断。',
    'obligations-13': '第 8 节逐次列 rc 255 的出处。',
    'obligations-14': '第 3 节比较 00:48 绑定读数与归档值；其后未核。',
    'obligations-16': '新第 11 节引用户准许的原句。',
    'obligations-17': '同 ' + N + '2。',
}
if sorted(FIX) != sorted(i for _, i, _, _ in upheld):
    sys.exit('STOP: handling ids %s differ from upheld ids' % sorted(set(FIX) ^ set(i for _, i, _, _ in upheld)))

COPY = [(wf_src, 'REPORT_W2_MAP_WORKFLOW_RESULT.json'), (jn_src, 'REPORT_W2_MAP_WORKFLOW_JOURNAL.jsonl'),
        (js_src, 'REPORT_W2_MAP_WORKFLOW_SCRIPT.js')]
for s_, n_ in COPY:
    if sha(s_) != sha(R / n_):
        sys.exit('STOP: saved copy %s differs from its source' % n_)
OUTP = R / 'REPORT_CL308_WAVE2_DRAFT_r2.md'
if OUTP.exists():
    sys.exit('STOP: %s exists already' % OUTP.name)
cref = dict((n, '`wave2/records/%s`（`%s`）' % (n, sha(s))) for s, n in COPY)

# ================= document
now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
L = [
    '# CL308 第二波最终报告（种子 20261008）：W2A、十个正幅分区、封存与验收全部完成',
    '',
    '写前读钟：%s（+08:00）。依据派发 %s 与裁定 %s，计划 %s。本报告不批准、不启动任何东西。' % (now, ref(DISP), ref(RUL477), ref(PLAN)),
    '本版是第二版：数字、时刻、摘要与引文都由 %s 从保存的文件读出。第一版草稿 %s 经只读交叉核对，确认 32 处要改，逐条处理见第 17 节；'
    '越界调用的记录 %s 与审查方裁定 %s。本版没有用任何代理。' % (ref(X / 'make_report_w2_03.py'), ref(R / 'REPORT_CL308_WAVE2_DRAFT.md'), ref(R13), ref(CL640)),
    '',
    '## 1 结论',
    '',
    '- 链 W2A（`plan_W2A.txt`）%s 开始、%s 结束；链 W2B（`plan_W2B.txt` `%s`）%s 开始，启动器记下 `CHAIN_ENDED` %s，`rc %d`、`stops %s`；`%s`。'
    % (show_t(w2a_start), show_t(w2a_done), w2b_plan, show_t(w2b_start), show_t(ended_t), ended['rc'], ended['stops'], chain_w2b),
    '- 有 stage 行的 %d 个阶段（k、伪真值、R、V、钉、钉核对、十个分区、封存、验收）全部 `rc=0`；`roster_w2` 的 stage 行没有取回，它的结果见第 4 节。' % len(rcs),
    '- ROSTER 对 20261008 通过（第 4 节）；K、伪真值、R、V、钉与绑定五份核对全部 `different 0`；十个分区各 59 项、不符 0；封存与验收 %s，%s，逐项值 %s。'
    % (seal_summary[0], seal_summary[1], seal_summary[3]),
    '- 守卫计数：十个分区与封存、验收的 H5GUARD 全为 0（第 12 节）；没有 STOP、YIELD 或未查守卫。',
    '- 请审查方看的三件事：种子 08 的 R、V 不在第二波代码钉的 `gate_receipts` 里（第 6、13 节）；封存与验收期间 CL286 与 GPU 1 的占用者未核（第 13 节）；已交付记录里要更正的几处（第 10 节）。',
    '',
    '## 2 各阶段用时',
    '',
    '| 阶段 | 开始 | 结束 | 用时 | rc | 来源 |',
    '|---|---|---|---|---|---|',
    '| 链 W2A | %s | %s | %s | — | `%s` |' % (show_t(w2a_start), show_t(w2a_done), dur(w2a_start, w2a_done), rel(RAWA)),
    '| roster_w2 | （stage 行未取回） | — | — | （未取回） | H5GUARD 行时刻 `%s`，在链开始与 k_w2 开始之间（`%s`） |' % (roster_h5, rel(RAWA)),
]
for name, x in (('k_w2', k), ('pseudo_w2', pz), ('r_20261008', rr), ('v_20261008', vv), ('pin_w2', pin), ('pincheck_w2', pinc)):
    L.append('| %s | %s | %s | %s | %s | `%s` |' % (name, show_t(x[0]), show_t(x[1]), dur(x[0], x[1]), x[2], rel(x[3])))
L += [
    '| 等 PUSH58_DONE 与 W2A 结束 | 启动器上膛 %s | 条件满足 %s | %s | — | `%s`；`%s` |'
    % (show_t(arm_t), show_t(cond_t), dur(arm_t, cond_t), rel(R / 'LAUNCHER_ARM_OUTPUT.txt'), rel(RAWA)),
    '| 启动器决定 | %s | — | — | `%s`（%s） | `%s` |' % (dec['time'], dec['decision'], dec['reason'], rel(R / 'review_w2a_close' / 'DECISION.json')),
]
for P, a, b, rc, p in pos:
    L.append('| pos_20261008_%s | %s | %s | %s | %s | `%s` |' % (P, show_t(a), show_t(b), dur(a, b), rc, rel(p)))
L += [
    '| seal_20261008 | %s | %s | %s | %s | `%s` |' % (show_t(seal[0]), show_t(seal[1]), dur(seal[0], seal[1]), seal[2], rel(SEALRAW)),
    '| accept_20261008 | %s | %s | %s | %s | `%s` |' % (show_t(acc[0]), show_t(acc[1]), dur(acc[0], acc[1]), acc[2], rel(SEALRAW)),
    '| 链 W2B（到 CHAIN_ENDED） | %s | %s | %s | %d | `%s` |' % (show_t(w2b_start), show_t(ended_t), dur(w2b_start, ended_t), ended['rc'], rel(SEALRAW)),
    '',
    '- 十个分区合计 %s；封存加验收 %s；从链 W2A 开始到 `CHAIN_ENDED` %s。'
    % ('%.1f min' % (sum((b - a).total_seconds() for _, a, b, _, _ in pos) / 60), dur(seal[0], acc[1]), dur(w2a_start, ended_t)),
    '- 归档（ssh_log #%s）与部署（#%s）各只一次调用，时刻见第 3 节两份状态记录；它们没有 stage 行。' % (ssh_archive, ssh_deploy),
    '',
    '## 3 归档与部署清单',
    '',
    '- 第 1 步状态 %s；第 2 步状态 %s；第 5 步（等 PUSH58_DONE）%s；`PUSH58_DONE.md` %s。' % (ref(S1), ref(S2), ref(S5), ref(PUSH58)),
    '- 两步用到的 ssh_log 编号：%s。' % '、'.join('#' + x for x in ssh_steps),
    '- 归档记录 %s：时刻 `%s`，`all_equal %s`，`code_wave1_equals_wave1_pin %s`，`ktest_renamed %s`。'
    % (ref(ARCH), arch['time'], arch['all_equal'], arch['code_wave1_equals_wave1_pin'], arch['ktest_renamed']),
    '',
    '- 第 1 步状态原句：“%s”' % ro_line.strip('- '),
    '- 第二波期间 `gates_wave1` 没有变：11-23 00:48 的绑定读数 %s（`%s`）里 `gates_wave1/` 的 %d 份与 `code_wave1/` 的 %d 份，摘要逐份等于下表的归档值（本脚本比较）。那次读数之后到链结束，未再读（未核）。'
    % (ref(bind_raw), bind_ssh, len(arch['gates_wave1']), len(arch['code_wave1'])),
    '',
    '复制到 `work/gates_wave1/` 的 %d 份（逐份 `equal`）：' % len(arch['gates_wave1']),
    '',
    '| 文件 | 摘要 | 字节 | equal | 来源 |',
    '|---|---|---|---|---|',
] + ['| `%s` | `%s` | %s | %s | `%s` |' % (e['file'], e['archived_sha256'], e['bytes'], e['equal'], e['source']) for e in arch['gates_wave1']] + [
    '',
    '- 移到 `work/gates_wave1_moved/`（`mv`，不删除）的 %d 份：%s。' % (len(arch['moved_to_gates_wave1_moved']),
                                                         '；'.join('`%s` `%s`' % kv for kv in sorted(arch['moved_to_gates_wave1_moved'].items()))),
    '- 第一波钉住的三个文件，复制到 `work/gates_wave1/code_wave1/`：%s。' % '；'.join('`%s` `%s`' % kv for kv in sorted(arch['code_wave1'].items())),
    '- 留在 `work/gates/` 的 %d 份：%s。' % (len(arch['remaining_in_gates']), '、'.join('`%s`' % x for x in arch['remaining_in_gates'])),
    '',
    '部署清单 %s（%d 项；三个种子文件等于本机拟议版本，本脚本重算相同）：' % (ref(MAN), len(man)),
    '',
    '| 文件 | 摘要 |',
    '|---|---|',
] + ['| `%s` | `%s` |' % (f, dg) for f, dg in sorted(man.items())] + [
    '',
    '第 2 步状态记录的部署核对与处理（原样）：',
    '',
] + ['> ' + x for x in deploy_lines] + [
    '',
    '- 偏离记录 %s，各节标题：%s。' % (ref(DEV), '；'.join('`%s`' % cell(x) for x in dev_heads)),
    '- 偏离记录里计划的摘要写成 `%s`，正确的是 `%s`（本脚本重算计划文件）；勘误 %s 与 %s 已写明，偏离记录不重出。'
    % (dev_plan, plan_sha, ref(ERR), ref(ERRA)),
    '- 第 2 步状态记录里 241 上三份 diff（%s）与本机拟议目录的三份 diff（%s）摘要不同；两组在不同地方生成，没有比较内容（未核）。'
    % ('、'.join('`%s` `%s…`' % x for x in w2notes), '、'.join('`%s` `%s…`' % (p, dg[:8]) for p, dg in prop_diffs)),
    '',
    '## 4 20261008 的 ROSTER、K、伪真值、R、V 与代码钉',
    '',
    '- **ROSTER**：`roster_w2` 写出后 10:39 的只读读数 ssh_log #1415（脚本 `%s`，第一波日志里的一行），输出 %s。下面是它的第 3 行到 `=== end` 之前（第 1、2 行是两张卡的显存读数，未列）：'
    % (roster_call[0]['script'], ref(R1415)),
    '',
    '```',
] + roster_lines + [
    '```',
    '',
    '- 封存时 241 上 ROSTER 回执的摘要 `%s`，与该读数第一行相同。' % recs['GATE_ROSTER.json'][0],
    '- 保存的核对脚本只用了这份读数的一部分：W2A 收尾核对取它的 GATE_ROSTER 摘要（`%s`）；绑定核对取两份身份映射的摘要与身份映射规则那一行。`passed`、`per_seed`、`totals_ok`、`ledger digests bound` 几行没有被任何保存的脚本比较，依据只是这份读数本身。'
    % w2a_roster.strip(),
    '- R 的调查分支跑了（R 核对输出原样）：',
    '',
    '```',
] + r_inv + [cell(r_inv_json, 400) + '（全文见 R 核对输出）', '```', '',
    '- 验收回执 `ACCEPT_20261008.json`：`%s`，%s 字节（封存时 241 上的读数）。' % (recs['ACCEPT_20261008.json'][0], recs['ACCEPT_20261008.json'][1]),
    '',
    '| 核对 | 输出 | 汇总 | 值 | 没比的 |',
    '|---|---|---|---|---|',
] + ['| %s | %s | `%s` | %s | %s |' % (name, ref(p), summ, '；'.join('`%s`' % cell(x) for x in extra) or '—', cell(nc))
     for name, p, summ, extra, nc in chk_rows] + [
    '',
    '- 本机保存的回执副本与封存时 241 上的摘要逐份相同：%s。' % '；'.join('`%s` `%s`' % (n, recs[n][0]) for n, _ in local),
    '- 伪真值回执自己的状态字段：`%s`（%s；与第一波同一字段相同，见伪真值核对）。' % (pseudo_status.strip().rstrip(','), ref(R / 'review_pseudo_w2' / 'GATE_PSEUDOTRUTH.json')),
    '- 第二波代码钉的 `gate_receipts`：%s。' % '、'.join(pin_names),
    '',
    '## 5 十个分区与封存、验收',
    '',
    '“最低余量”照各分区余量记录：时刻、当时空闲 MiB、距要求；距要求 = 空闲加本任务进程再减 8192（推断，即若此刻准入会读到的空闲）。N1_0、N1_1 没有余量记录。',
    '',
    '| 分区 | 起止 | 用时 min | 核对 | 守卫 ticks | 准入时空闲 MiB | 最低余量 | 状态记录 | 交付清单 |',
    '|---|---|---|---|---|---|---|---|---|',
] + ['| %s | %s 至 %s | %s | `%s` | %s | %s | %s | %s | %s |'
     % (P, a, b, mins, summ, ticks, free, ('%s，%s MiB，距要求 %s' % low) if low else '（无余量记录）', ref(st), ref(lst))
     for P, a, b, mins, summ, ticks, free, low, c, st, lst, _ in prow] + [
    '',
    '- 十份核对输出都由同一个核对脚本 `check_partition_02.py` 写出（每份第一行的脚本与摘要）。N1_0 到 N1b_0 的取回、核对、状态与余量由本会话逐条运行（N1b_0 的取回没有经 `run_check2.sh`，第 8 节）；N1b_1 起由存好的复核脚本 `review_partition_02.sh` 一次运行（CL566）。RAW 与核对输出只在未查守卫为 0 时交付（CL557 对 s89 守卫行的要求），十份都满足。',
    '- 封存与验收：%s。`%s`；`%s`；`%s`；`%s`。' % (ref(SEALREC), seal_summary[0], seal_summary[1], seal_summary[2], seal_summary[3]),
    '- 只在 08 上才走的分支（CL557 第 2 节）：第一次在真实输出上执行 %d 项，“本波”预期为 False 的 %d 项，观察值都等于预期值；逐项见封存记录第 2 节。' % (n_first, n_flip),
    '',
    '```',
    seal_values,
    seal_res,
    acc_res,
    '```',
    '',
    '## 6 读取器两波配置应填的路径与摘要（计划第 3.5 节，方案二）',
    '',
    '计划第 3.5 节原文：',
    '',
] + ['> ' + x for x in plan35 if x.strip()] + [
    '',
    '路径由 `cl308_common.py` 的 `T = %r`（本机拟议副本，摘要等于部署清单）与计划给的相对位置拼出；摘要分别取自归档记录（第一波）、封存时 241 上的读数（第二波）、部署清单与 `LEDGER_SHA`。' % T,
    '',
    '| 配置 | 项 | 241 上的路径 | 摘要 |',
    '|---|---|---|---|',
] + ['| %s | %s | `%s` | %s |' % (a, b, c_, ('`%s`' % dg) if re.fullmatch(r'[0-9a-f]{64}', dg) else dg) for a, b, c_, dg in cfg] + [
    '',
    '- 第一波三个种子文件的真实位置是 `work/gates_wave1/code_wave1/`：绑定读数的请求写作 `%s`（%s），读数里的标签 `code_wave1/…` 是简写。' % (bind_label.strip(), ref(bind_req)),
    '- P、T、U 在 `gates/` 与 `gates_wave1/` 里字节相同（本脚本比较了两处摘要）；方案二按计划指第一波那份。',
    '- 种子 08 的 R、V 由封存与绑定记录绑定，不在第二波代码钉的 `gate_receipts` 里（第 4、13 节）。',
    '- 封存时 241 上 `work/gates/` 的读数（%s 的 `REC` 行：文件、摘要、字节）：' % ref(SEALRAW),
    '',
    '| 文件 | 摘要 | 字节 |',
    '|---|---|---|',
] + ['| `%s` | `%s` | %s |' % (k_, v[0], v[1]) for k_, v in recs.items()] + [
    '',
    '## 7 交付清单',
    '',
    '| 清单 | 行数 |',
    '|---|---|',
] + ['| %s | %d |' % (ref(p), len(sums(p))) for p in DL] + ['| %s | %d |' % (ref(L475), len(sums(L475))), '',
    '## 8 事件、连接中断与裁定',
    '',
    '- 02:09 的连接中断：%s；09:47 的连接中断与 N1b_0 读取的偏差：%s。' % (ref(OUT), ref(CON)),
    '- N1b_0 的读取没有经 `run_check2.sh`：“%s”。CL566 之后其余分区只用存好的复核脚本（%s）。' % (cell(slip.strip('- ')), ref(CL566R)),
    '- 看门事件：12:02 `gpu0_unreadable:3288901`（%s 第 4 节）；20:23 `gpu0_unreadable:4024843`（%s 第 3 节）。两次都对 241 没有任何动作，重新布置看门。' % (ref(CL566R), ref(N21A)),
    '- 按住脚本：%s；第二波全部 SSH 调用（第 15 节）里脚本名含 `s87` 的 %d 次。十个分区核对的“未查守卫”一行全部 PASS（%d 行）。'
    % (cell(hold_line.strip('- ')), len(s87), sum(1 for x in unchecked10 if x.startswith('PASS'))),
    '- 退出码不为 0 的 SSH 调用逐次出处：',
    '',
] + ['  - #%s `%s` rc %s：“%s”（%s）' % (c['ssh_log_n'], c['script'], c['rc'], cell(h), ref(src)) for c, h, src in rc255] + [
    '',
    '- 报告交叉核对里一次越界的工具调用（Grep 指向不存在的路径，没有读到文件）：记录 %s，清单 %s；CL640：“%s”“%s”'
    % (ref(R13), ref(R13L), cell(cl640_l[0]), cell(cl640_l[1])),
    '',
    '| 文件 | 摘要 | 内容 |',
    '|---|---|---|',
] + ['| %s | `%s` | %s |' % (rel(p), sha(p), what) for _, p, what in RULINGS] + [
    '',
    '## 9 自己工具的问题（说明 02 B 节，单列，CL541 要求）',
    '',
    '依据：“%s”；CL600：“%s”。' % (cell(cl541_tools.strip('- ')), cell(cl600_own.strip('- '))),
    '',
] + ['%d. %s（%s）' % (i, cell(line.strip('- *')), rel(src)) for i, (_, line, src) in enumerate(cases, 1)] + [
    '',
    '- 第 1 例的结果：“%s”。' % cell(note02_rerun.strip('- ')),
    '- 第 4 例的原始输出：%s。' % '；'.join('%s `%s` → %s `%s`' % (ref(a), la, ref(b), lb) for a, la, b, lb in reh_lines),
    '- 第 5、6 例的裁定（CL557，记于 %s）：“%s”' % (ref(recv), cell(cl557_rul.strip('- '))),
    '- 第 7 例第一次运行的输出：`%s`；第二次（_02）运行写出补充，rc 0。第 8 例是 CL600 所说的另一处（扫描包装脚本补入清单）。第 9 例：本报告第一版生成脚本第一次运行的输出 %s。'
    % (n1b3_stop, ref(R / 'REPORT_W2_MAKE_OUTPUT.txt')),
    '- 起稿后、第一次运行前原地改的草稿（CL571 定界，裁定不算违规）：%s 的“%s”一节。' % (ref(N1B1A), draft_sec.lstrip('# ')),
    '',
    '## 10 更正（已交付的记录不改，以这里与所注记录为准）',
    '',
    '1. 余量记录里那句固定推断与数据不符：见 `STATUS_W2_PARTITION_N1b_2_ADDENDUM.md` 第 2 节与 CL600 第 3 节；只有 N1_2 一次成立。',
    '2. %s 原句：“%s” 前半句（07 不打印 TAG）对；后半句写错：07 演练的 VALUES 输出 %s 里 DETAIL 共 %d 行，按位置是 %d 处（%s）；封存记录写的“%s”数的是行的种类。'
    % (ref(recv), cell(recv_full), ref(VAL07), len(det07), len(det07_places), '、'.join('`%s`' % x for x in det07_places),
       cell(re.search(r'DETAIL 出现在 5 处', seal5).group(0))),
    '3. %s 第 3 节说发送内容扫描列出的是“发送文件”：“%s”。其中 `resume01/make_addendum_n2_0.py` 是本机脚本，没有发送；那份扫描列的是本窗新建、可能发送的脚本与请求体。'
    % (ref(N21A), cell(n21_full)),
    '4. 偏离记录里计划的摘要错一个字符（第 3 节）。',
    '5. `STATUS_W2_NOTE02_ADOPTION_AND_AUDIT.md` 第六节标题“一例”：“%s”。' % cell(note02_count.strip('- ')),
    '6. 后来补进交付清单的文件：%s。N1b_2 的覆盖说明：“%s”。' % ('；'.join('`%s` 于 %s' % (a, lp.name) for a, lp, _ in add_lists), cell(n1b2_cov[:80])),
    '7. 2026-11-23 23:03 有一条命令把一份扫描的一段重定向到本机 `/tmp/s2_seal.txt`（任务目录之外，没有删除），落在第 16 节第一个扫描窗里。',
    '8. 本报告第一版草稿 %s 不改，以本版为准；它的 32 处见第 17 节。' % ref(R / 'REPORT_CL308_WAVE2_DRAFT.md'),
    '',
    '## 11 已披露的偏离与违规（汇总）',
    '',
    '- 补充 01 闸门（%s）的决定（原样）：' % ref(G01),
    '',
] + ['> ' + x for x in gate_dec[:4]] + [
    '',
    '- 补充 02（%s）对其中两项的结论：“%s”“%s”' % (ref(P02), cell(gate_dec[4]), cell(gate_dec[5])),
    '- 其余已在本报告各节写明的：偏离记录里计划摘要错一个字符（第 3 节）；N1b_0 取回没经运行器（第 8 节）；`/tmp` 重定向（第 10 节）；起稿后原地改的草稿（第 9 节）；报告交叉核对里的一次越界调用（第 8 节，CL640 不另登记）；种子 08 的 R、V 不在代码钉里（第 13 节）。',
    '- 子代理与工作流：%s 原句“%s”。之后各次只读工作流的代理调用扫描见第 16 节。工作流运行环境里我没有用到把代理工具限制为只有 Read 的设置，靠提示里的规定与事后扫描。'
    % (ref(NOTE02), cell(perm.strip('- '))),
    '',
    '## 12 真值与守卫计数',
    '',
    '- 本任务没有读真值的步骤（照各派发）。取回本机的是各阶段的读数 RAW（%d 份，合计 %d 字节，内容是计数、摘要、回执与元数据）；预测分片（约 35 GB）留在 241。' % (len(raws), raw_bytes),
    '- 十个分区核对：%s。' % '；'.join('%s `%s`' % (P, x) for P, x in h5_part),
    '- 封存与验收核对：%s。' % '；'.join('`%s`' % x for x in h5_seal),
    '- 封存读数：`%s`；链结束时的看门读数 `%s`：`%s`。' % (h5_all, WF.name, w_h5),
    '',
    '## 13 未核（CL539、CL541 要求写明的各项与其他）',
    '',
    '- CL539：“%s”' % cell(cl539_line.strip('- ')),
    '  - 身份映射的行：没有逐行比；它的规则在 10:39 读数里检查过（第 4 节 `identity map` 一行），之后只比摘要。',
    '  - 读取器的三处源码比对（compare_common、compare_config、compare_sandbox）：本任务没有运行读取器，未核。',
    '  - CL250 账本：本任务的核对没有比；封存只抄常量，验收自己算了账本摘要（封存核对“not compared”一行）。',
    '- 绑定核对没比的：`%s`' % cell(binding_notcmp),
    '- 分区核对没比的：`%s`' % cell(part_notcmp),
    '- 封存核对没比的：`%s`' % cell(seal_notcmp),
    '- CL541：“%s”' % cell(cl541_list.strip('- ')),
    '- CL541：“%s” 两份：' % cell(cl541_dev33.strip('- ')),
    '',
] + rel541 + [
    '',
    '- CL417 的缺口（补充 01 状态记录）：%s' % '；'.join('“%s”' % cell(x.strip('- ')) for x in cl417),
    '- 封存记录 %s 第 6 节（原样；其中的节号指那份记录）：' % ref(SEALREC),
    '',
] + ['> ' + x for x in seal_open if x.strip()] + [
    '',
    '## 14 原样收入的说明',
    '',
    '- 补充 01 闸门要求：“%s”；该闸门第 8 项：“%s”' % (cell(gate8_ask.strip('- ')), cell(gate8_full)),
    '- %s：' % ref(N7),
    '',
] + ['> ' + x for x in note_body(N7)] + [
    '',
    '- %s：' % ref(NS),
    '',
] + ['> ' + x for x in note_body(NS)] + [
    '',
    '## 15 ssh_log 编号',
    '',
    '- 第一波日志 %s 封存后追加的 %d 次（封存版本 %s，%d 行）：编号最小 #%s、最大 #%s（按行序不全递增）。'
    % (ref(w1log), len(w1after), ref(sealed), n_sealed, min(c['ssh_log_n'] for c in w1after), max(c['ssh_log_n'] for c in w1after)),
    '- 第二波日志 %s：%d 次，编号最小 #%s、最大 #%s。' % (ref(R / 'ssh_calls.jsonl'), len(calls), min(c['ssh_log_n'] for c in calls),
                                               max(c['ssh_log_n'] for c in calls)),
    '- 两份合计 %d 次；退出码不为 0 的 %d 次，逐次出处见第 8 节。ROSTER 读数 #1415 是第一波日志追加部分的一行（`%s`，rc %s）。'
    % (len(allw2), len(bad), roster_call[0]['script'], roster_call[0]['rc']),
    '',
    '## 16 范围记录与扫描',
    '',
    '本报告两版的写作期间共三个扫描窗（节标题按行首识别）。本版生成脚本的运行在最后一窗之后，随本版交付另扫。',
    '',
] + sum([['- 命令扫描 %s：`%s`；`%s`。第 1 节标出 %d 行：%s。第 3 节（Write / Edit）%d 行：%s。'
          % (ref(cp_), win, cnt, len(f1), '；'.join('`%s`' % cell(x) for x in f1) or '无', len(w3), '；'.join('`%s`' % cell(x) for x in w3) or '无'),
          '  发送内容扫描 %s：`%s`；扫过的文件：%s；`%s`。' % (ref(bp_), fl, '；'.join('`%s`' % x for x in bfiles) or '无', cell(nc))]
         for cp_, bp_, win, cnt, f1, w3, bfiles, fl, nc in scan_rows], []) + [
    '- 本报告取材的只读定位工作流 `%s`（7 个代理，只准用 Read 读点名文件，提示原样带纪律第 13 条；它只定位行号，结论不入报告）：%s；%s；%s；代理调用扫描 %s：`%s`。'
    % (MAPRUN, cref['REPORT_W2_MAP_WORKFLOW_RESULT.json'], cref['REPORT_W2_MAP_WORKFLOW_JOURNAL.jsonl'], cref['REPORT_W2_MAP_WORKFLOW_SCRIPT.js'],
       ref(AGM), agm_line),
    '- 第二波全部代理调用扫描（`outside` 不为 0 的三份：NOTE02S01 的中间输出是第 9 节第 1 例的解析错误，重跑为 0；SEALPREP 第一份是第 9 节第 6 例，CL557 裁定不登记；报告交叉核对一份见第 8 节，CL640 不另登记）：',
    '',
    '| 扫描 | 结果 |',
    '|---|---|',
] + ['| %s | `%s` |' % (ref(p), cell(t)) for p, t in ag_rows] + [
    '',
    '## 17 第一版草稿经交叉核对确认要改的 32 处与本版的处理',
    '',
    '交叉核对结果 %s；代理调用扫描见第 16 节。“内容”是代理原话的开头。' % ref(XCC),
    '',
    '| 编号 | 类别 | 内容 | 本版的处理 |',
    '|---|---|---|---|',
] + ['| %s | %s | %s | %s |' % (i, s_, cell(c_, 160), FIX.get(i, '（缺处理说明）')) for _, i, s_, c_ in upheld] + [
    '',
]
doc = '\n'.join(L).encode('utf-8')
with open(OUTP, 'xb') as g:
    g.write(doc)
print(OUTP.name, sha(OUTP))
print(doc.decode('utf-8'))
