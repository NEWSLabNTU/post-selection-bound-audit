"""r3 of make_p5_doc.py: r2 (ba033925) plus one block before the claims, own-tool fix after the v6 gate's superseded
stage refused the 08 r1 draft: OWNER_RULINGS_IN_CHAT_20261207.txt gained a newer sibling _02 (the Delta_WF release
handover, a separate ruling). r3 binds _02 by a sha claim and adds the gate's documented line
"SUPERSEDED-OK OWNER_RULINGS_IN_CHAT_20261207.txt <reason>". Nothing else changed.
r2 of make_p5_doc.py (ac6d1d06), own-tool fix after the v6 gate refused the 07 r1 draft (two flags): no N01 nonvalue
claim (the document has no Kind line, so the gate does not know 'nonvalue' and P2 does not apply), and claim tags that
end a generated sentence are placed before its final period, so the gate's sentence split keeps them with the sentence.
The one-use line (06 sheet line 70) stays byte for byte. Nothing else changed.
CL1001 P5: write the unsigned F3-and-scoring document of one seed and its side-by-side reconciliation attachment.
Built on seed 06's F3 sheet r2 (0a36b18b) and scoring preparation r3 (a3ce6ee7). Every claim digest or count is
computed here from the PC file it cites, so the claims block is the measured state at generation time; the v6 gate
re-checks every claim. The one-use rule is copied from line 70 of the 06 sheet byte for byte (asserted).
usage: python -B make_p5_doc.py SEED REV CHAIN_READ SCORE_READ
  CHAIN_READ / SCORE_READ = ssh_log numbers (241) whose stdout holds the full chain outputs and the full scoring
  outputs of the seed's P4 rehearsal (CHECK lines, RESULT lines, BWRAP command, version, /tmp3 host check).
Outputs (new files, never overwritten): p5_sNN/UNSIGNED_CL1001_SNN_F3_AND_SCORING_<REV>.md and
p5_sNN/RECONCILIATION_CL1001_SNN_<REV>.md; prints both digests."""
import hashlib
import json
import re
import sys
from pathlib import Path

TASK = Path(__file__).resolve().parents[1]
T5 = TASK.parent
seed, rev, chain_n, score_n = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
nn = str(seed)[-2:]
TASKREL = TASK.relative_to(T5).as_posix()
P5 = TASK / f'p5_s{nn}'
ROOT = f'/home/thsxw/cl812_s{nn}_rehearsal_01'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
PATHS = f'{ROOT}/candidate_01:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code'
S06 = 'cl812_wayformer_s06_dev_scoring_prelaunch'
FR06 = f'{S06}/final_review_s06_20261205'
SSH = 'cl131_post_seed2_tools/phase_b/ssh_log'
SEEDCFG = {
    20261007: dict(delivery='cl788_wayformer_ledger_stage_b/records/S07_DELIVERY_20261206.json',
                   ckpt='/tmp3/thsxw_wf/train/formal-s20261007-v1/checkpoints/epoch=150-b0f892601a67d454b.ckpt',
                   ckpt_sha='1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f'),
    20261008: dict(delivery='cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json',
                   ckpt='/tmp3/thsxw_wf/train/formal-s20261008-v1/checkpoints/epoch=150-b38af0583069d4375.ckpt',
                   ckpt_sha='112099a1fc6f7e1a8368616cf1ea99ed418860bde45c550aedfb959f941f33d5')}[seed]
A1 = '5b9acfa2865f6d51fc5ab2d7dbf5bf7414d25fe34c6a5f71f9d1c004612279c9'
IDS = 'e20e418b8c7fc1f7db4e591f2ca5d852de01e8d8467d2a9fe45050bbf456fd35'
WSET = 'eca005f9d6fd9b929cfe270bb1f6a7319a29314ac4842b4ee4171eed8448e3a6'
CACHE = '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'


def fsha(rel):
    return hashlib.sha256((T5 / rel).read_bytes()).hexdigest()


def count(rel, rx):
    text = (T5 / rel).read_bytes().decode('utf-8', 'replace').replace('\r\n', '\n').split('\n')
    return sum(1 for line in text if re.search(rx, line))


claims, ids = [], {}


def C(key, kind, rel, val=None):
    """register a claim once; returns its tag."""
    if key in ids:
        return ids[key]
    cid = f'C{len(claims) + 1:02d}'
    if kind == 'sha':
        line = f'{cid} | sha | {rel} | {fsha(rel)}'
    elif kind == 'out':
        n = count(rel, val)
        assert n >= 1, (rel, val)
        line = f'{cid} | output | {rel} | regex {val} | exactly {n}'
    elif kind == 'line':
        n, want = val
        got = (T5 / rel).read_bytes().decode('utf-8').replace('\r\n', '\n').split('\n')[n - 1]
        assert want in got, (rel, n, want)
        line = f'{cid} | line | {rel} | {n} | contains "{want}"'
    claims.append(line)
    ids[key] = f'[{cid}]'
    return ids[key]


# ---- fixed context claims (C01..C08 keep the roles of the 06 sheet's C05/C06/C07 at C05/C06/C07)
DISPATCH = f'{TASKREL}/DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md'
c_disp = C('dispatch', 'sha', DISPATCH)
c_rul = C('rulings', 'sha', f'{TASKREL}/records/OWNER_RULINGS_IN_CHAT_20261207.txt')
c_f3sheet = C('f3sheet', 'sha', f'{FR06}/UNSIGNED_CL812_S06_MINIMUM_USABILITY_GATE_r2.md')
c_prep = C('prep', 'sha', f'{FR06}/records/scoring_preparation/UNSIGNED_SCORING_PREPARATION_r3.md')
c_walk = C('walk', 'sha', f'{FR06}/WALK_CL812_S06_DEV_r3.md')
c_evid = C('evid', 'sha', f'{FR06}/EVIDENCE_CL812_S06_DEV_r3.md')
c_hand = C('hand', 'sha', f'{FR06}/HANDOFF_CL812_S06_PRE_READ_CLOSURE_r2.md')
assert (c_walk, c_evid, c_hand) == ('[C05]', '[C06]', '[C07]')
c_req06 = C('req06', 'sha', f'{FR06}/records/scoring_preparation/SCORING_REQUEST_DRAFT.json')
c_cond1 = C('cond1', 'line', DISPATCH, (23, 'Scoring starts after the F3 log transaction has reconciled and the F3 receipt passes'))
c_cond2 = C('cond2', 'line', DISPATCH, (24, 'differs from the signed draft in the F3 receipt reference and the release fields, and in nothing else'))
c_cond3 = C('cond3', 'line', DISPATCH, (25, 'returns to the owner, and scoring does not start'))
c_both = C('both', 'line', DISPATCH, (27, 'The owner may sign the F3 section alone and the scoring section later'))
sheet_lines = (T5 / f'{FR06}/UNSIGNED_CL812_S06_MINIMUM_USABILITY_GATE_r2.md').read_bytes().decode('utf-8').replace('\r\n', '\n').split('\n')
ONE_USE = sheet_lines[69]
assert ONE_USE.startswith('**One-use accounting.** From snapshot through reconciliation') and ONE_USE.endswith('[C05][C06][C07]')
c_l70 = C('l70', 'line', f'{FR06}/UNSIGNED_CL812_S06_MINIMUM_USABILITY_GATE_r2.md', (70, '**One-use accounting.** From snapshot through reconciliation'))
c_dec06 = C('dec06', 'line', f'{FR06}/UNSIGNED_CL812_S06_MINIMUM_USABILITY_GATE_r2.md', (72, 'Both mean and upper endpoint must be strictly negative for each computable comparison'))

# ---- this seed's drafts
c_unl_f3 = C('unl_f3', 'sha', f'{TASKREL}/p5_s{nn}/minimum_usability_gate.unlock.DRAFT.json')
c_unl_sc = C('unl_sc', 'sha', f'{TASKREL}/p5_s{nn}/scoring.unlock.DRAFT.json')
c_req_f3 = C('req_f3', 'sha', f'{TASKREL}/p5_s{nn}/F3_REQUEST_DRAFT.json')
c_req_sc = C('req_sc', 'sha', f'{TASKREL}/p5_s{nn}/SCORING_REQUEST_DRAFT.json')
c_req_diff = C('req_diff', 'sha', f'{TASKREL}/p5_s{nn}/P5_REQUESTS_DIFF_vs_06.txt')
c_unl06 = C('unl06', 'sha', f'{S06}/drafts/minimum_usability_gate.unlock.DRAFT.json')
c_p1diff = C('p1diff', 'sha', f'{TASKREL}/records/bundle_s{nn}/P1_DIFF_vs_06.diff')
c_deploy = C('deploy', 'sha', f'{TASKREL}/records/SEND_deploy_s{nn}_01.json')

# ---- static bindings: (field, locator, tag, reconciliation source, qualification, 06 counterpart)
rows = []
MAN = f'{TASKREL}/records/bundle_s{nn}/candidate_01/candidate_manifest.json'
man = json.loads((T5 / MAN).read_bytes())
rows.append(('Seed bundle manifest', f'{ROOT}/candidate_01/candidate_manifest.json', C('man', 'sha', MAN), MAN,
             'PC copy of the deployed manifest; deploy verified every member at 241', 'changed (seed constants only)'))
mods = [('CLI entry (F3)', 'scoring_entries.py'), ('Bundle module', 'access_io.py'), ('Bundle module', 'f3_inputs.py'),
        ('Bundle module', 'preconditions.py'), ('Bundle module', 'registered_scores.py'), ('Bundle module', 'packing_gate.py'),
        ('Pinned ordinal source', 'cl807_forward.py')] + [('Bundle module', f'wfledger/{m}') for m in
                                                          ('__init__.py', 'scoring.py', 'radii.py', 'ledger.py', 'history.py', 'adapter.py', 'packing.py', 'storage.py')]
man06 = json.loads((T5 / f'{S06}/records/candidate_01_manifest.json').read_bytes())
for field, m in mods:
    d = man[m]
    rows.append((field, f'{ROOT}/candidate_01/{m}', C(f'mod_{m}', 'out', MAN, d), MAN, 'member digest in the seed manifest',
                 'same as 06' if man06.get(m) == d else 'changed (seed constants only)'))
for m in ('scoring_entries.py', 'registered_scores.py'):
    rel = f'{TASKREL}/records/bundle_s{nn}/score_mask_01/{m}'
    rows.append((f'Score entry ({m})', f'{ROOT}/score_mask_01/{m}', C(f'mask_{m}', 'sha', rel), rel, 'PC copy deployed with the bundle', 'changed (seed constants only)' if m == 'scoring_entries.py' else 'same as 06 score_mask_01'))
for m in ('__init__.py', 'cache_build.py', 'common.py', 'ledger.py', 'model_adapter.py', 'native_rows.py', 'scoring.py', 'semantics.py'):
    rel = f'cl131_post_seed2_tools/tools/cl131/{m}'
    rows.append(('CL131 imported source', f'/home/thsxw/cl131/formal_s20261007/code/cl131/{m}', C(f'cl131_{m}', 'sha', rel), rel, 'PC reference bytes; unchanged from 06', 'same as 06'))
STEP1 = f'{TASKREL}/records/STEP1_142_RAW.txt'
rows.append(('Final checkpoint (identity)', SEEDCFG['ckpt'], C('ckpt', 'out', STEP1, SEEDCFG['ckpt_sha']), STEP1, 'step 1 read on 142; equals the formal HEADER at 241 (chain check)', 'seed-bound'))
DEL = SEEDCFG['delivery']
D = json.loads((T5 / DEL).read_bytes())
art, term = D['artefacts'], D['terminal']
CONT = term['decision']['path'].rsplit('/', 1)[0]      # 07: continuation_20261206_01, 08: continuation_20261206_02
rows.append(('Formal ledger INDEX', f'{ROOT}/ledgers/formal/INDEX.json', C('formal', 'out', DEL, art['formal_index']['sha256']), DEL, 'DELIVERY artefact; verified at 241', 'seed-bound'))
rows.append(('Cache INDEX', '/home/thsxw/cl788/full01_20261130_s05/full/cache/INDEX.json', C('cache', 'out', 'cl807_wayformer_noise_production/final_delivery_20261203/FINAL_EVIDENCE.json', CACHE),
             'cl807_wayformer_noise_production/final_delivery_20261203/FINAL_EVIDENCE.json', 'shared cache; equals this seed formal HEADER (chain check)', 'same as 06'))
RM = f'{TASKREL}/records/RELAY_s{nn}_receipts_MANIFEST.txt'
if (T5 / RM).exists():
    rm = {r.split()[1]: r.split()[0] for r in (T5 / RM).read_text().splitlines()}
    for g in ('RANK', 'B10'):
        rows.append((f'Production {g}', f'{ROOT}/pair_01/production_{g}.json', C(g, 'out', RM, rm[f'production_{g}.json']), RM, 'real CL807 gate receipt of this seed; fields checked at 241', 'seed-bound'))
rows.append(('Ordered formal window-set identity', f'{ROOT}/ledgers/formal/INDEX.json (registered ordinal projection)', C('wset', 'out', 'cl807_wayformer_noise_production/final_delivery_20261203/FINAL_EVIDENCE.json', WSET),
             'cl807_wayformer_noise_production/final_delivery_20261203/FINAL_EVIDENCE.json', 'equals the window set bound in this seed RANK and B10 (chain check)', 'same as 06'))
CH = f'{SSH}/{chain_n}_10.4.42.241/stdout.txt'
SC = f'{SSH}/{score_n}_10.4.42.241/stdout.txt'
c_chain = C('chain_sha', 'sha', CH)
c_score = C('score_sha', 'sha', SC)
rows.append(('Production A1 (this seed)', f'{ROOT}/production_a1_01/A1.primary/A1.json', C('a1', 'out', CH, f'PRODUCTION_A1 {A1}'), CH, 'computed at 241 without opening any H5; equal to the 06 production A1', 'same digest as 06'))
PREP = f'{S06}/records/S08_PRODUCTION_PREPARATION.json'
for field, loc, d in (('Build-bound group map', '/home/thsxw/cl812_s06_production_01/groups.json', '9fad0f6727af72800210fe1d81eac018b80124a301096d5979bea52abd4add8c'),
                      ('Real registration', '/home/thsxw/cl812_s06_production_01/wayformer_plan_v1_0.md', '405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e'),
                      ('Group-map build receipt', '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/build_receipt.json', '9430b15d284523afa9c0675391239dfc278a92f0e5c81cb9aaa95b4d245c0d55'),
                      ('Group-map provenance', '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/provenance.jsonl', '631e65ae6077ae08e6cd9d56eadeed034b756005caac7ebfa627f666200c51be'),
                      ('Matched evaluation identities', f'{ROOT}/production_a1_01/A1.primary/A1.json#identities_sha256', IDS)):
    rows.append((field, loc, C(f'prep_{d[:8]}', 'out', PREP, d), PREP, 'reused from 06: producer has no seed input', 'same as 06'))
B5 = 'cl447_wayformer_train_h5_build/evidence/s14/real/real/h5/dev-v1-wayformer-full/build_receipt.json'
rows.append(('Expected real target (stored digest)', '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/0.h5',
             C('h5', 'out', B5, 'b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560'), B5, 'stored digest only; not opened', 'same as 06'))
S03 = f'{S06}/records/S03_INPUTS.json'
rows.append(('F3 sources manifest', f'{ROOT}/candidate_01/S03_INPUTS.json', C('s03', 'sha', S03), S03, 'bundle member, byte-identical to 06', 'same as 06'))
for field, loc, d in (('F3 source: windows', '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/code/task_CL75_h5_serial_v4/inputs/dev_targets_ego.csv.gz', 'b8437ddb1b3bac204eeed86d3a992d6efeeb65127414cdf5af593395439c8b28'),
                      ('F3 source: matched', '/home/thsxw/cl131/cl149_gate/development_v2_matched_recordings.csv', 'fcbe0c2d94d85558d448c0eee92b1fbfba409a09bef02d74159d5a2fbc313c3d'),
                      ('F3 source: scene_manifest', '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json', '31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75'),
                      ('F3 source: scorer', '/home/thsxw/cl131/cl149_gate/ego_scorer.py', '2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5'),
                      ('F3 source: references', '/home/thsxw/cl131/cl149_gate/reference_predictors.py', 'c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb'),
                      ('F3 source: eligibility', '/home/thsxw/cl131/cl149_gate/eligibility_v1_0_1.py', '0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945'),
                      ('F3 source: cl149', '/home/thsxw/cl131/cl149_gate/cl149_gate.py', '3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8')):
    rows.append((field, loc, C(f's03_{d[:8]}', 'out', S03, d), S03, 'reused from 06: no seed input', 'same as 06'))
for field, key, loc in (('Certificate ledger INDEX', 'certificate_index', f'{ROOT}/pair_01/ledger/INDEX.json'),
                        ('Packing comparison receipt', 'compare', f'{ROOT}/pair_01/compare/RECEIPT.json'),
                        ('Packing differences', 'differences', f'{ROOT}/pair_01/compare/DIFFERENCES.jsonl'),
                        ('Disposition (access_check)', 'access_check', f'{ROOT}/pair_01/access_check.json')):
    rows.append((field, loc, C(key, 'out', DEL, art[key]['sha256']), DEL, 'DELIVERY artefact; verified at 241', 'seed-bound'))
RD = f'{TASKREL}/records/RELAY_s{nn}_disposition_r3.txt'
rows.append(('Paired-ledger decision', f'{term["decision"]["path"]} (copy {ROOT}/pair_01/disposition/decision.json)', C('decision', 'out', DEL, term['decision']['sha256']), DEL,
             'DELIVERY terminal decision; copy SHA-checked before and after', 'new for 07/08 (06 compare status ready)'))
dexp = json.loads((T5 / f'{TASKREL}/records/DISP_EXPECT_s{nn}_r3.json').read_bytes())
for f in ('investigation.json', 'owner.json'):
    rows.append((f'Decision reference: {f}', f'{CONT}/{f} (copy {ROOT}/pair_01/disposition/{f})', C(f'disp_{f}', 'out', RD, dexp['files'][f]), RD,
                 'digest named by the decision; copy SHA-checked before and after', 'new for 07/08'))

# ---- P4 evidence (synthetic rehearsal on the seed root)
ev = {k: C(f'ev_{k}', 'out', CH if k in ('inputs', 'a1', 'mf06') else SC, rx) for k, rx in (
    ('inputs', 'RESULT inputs PASS'), ('a1', 'RESULT a1 PASS'), ('mf06', 'P1_RUNTIME_REFUSAL'),
    ('rehearsal', 'RESULT rehearsal PASS'), ('order', 'CHECK order .* PASS'), ('counts', 'CHECK read_counts observed=\\[2915, 2915\\]'),
    ('cover', 'window_coverage observed=\\[2915, 2915, true\\]'), ('pb', 'primary_equals_backup observed=\\[true, true, true\\]'),
    ('f3pass', 'CHECK f3_passed_synthetic .* PASS'), ('f3pb', 'CHECK f3_primary_equals_backup .* PASS'), ('bwrapv', 'BWRAP_VERSION bubblewrap'), ('host', 'CHECK host_tmp3_absent .* PASS'),
    ('dafter', 'RESULT disposition after PASS'), ('scoredone', 'SCORE_DONE'))}
ev_mf = C('ev_mf', 'out', CH, 'REFUSAL .* log unchanged and no output') + C('ev_mf_check', 'out', SC, 'CHECK mustfail_.*_refused .* PASS')

# ---- document
L = []
L.append(f'# Unsigned F3 and registered scoring document | Wayformer seed {seed}')
L.append(f'Tier 3 - Opening the real development target spends the purpose of each section. {c_disp}{c_f3sheet}{c_prep}')
L.append('Action: none')
L.append('')
L.append(f'**UNSIGNED / HOLD — the coordinator checks this revision first; the owner signs after that gate.** Host 241. Split dev. Seed {seed}. {c_disp}')
L.append(f'Two sections, F3 (purpose minimum_usability_gate) and registered scoring (purpose scoring), each with its own unlock draft and log transaction. {c_disp}')
L.append(f'The owner may sign the F3 section alone and the scoring section later; this document supports both. {c_both}')
L.append(f'Built on seed 06\'s F3 sheet and scoring preparation; the request drafts differ from seed 06\'s accepted draft in seed-bound references, the blank release fields and the added decision reference. {c_f3sheet}{c_prep}{c_req06}{c_req_diff}')
L.append(f'This document grants no access. {c_disp}')
L.append('')
L.append('## Section F3 — purpose minimum_usability_gate')
L.append('')
L.append(f'**Reviewed command template** (documentary): `{PY} -B {ROOT}/candidate_01/scoring_entries.py f3 <final-real-request-path> <final-real-request-sha256>`, with the module search roots in order: {PATHS.replace(":", ", ")}. {ids["mod_scoring_entries.py"]}{c_f3sheet}')
L.append(f'Request draft: `p5_s{nn}/F3_REQUEST_DRAFT.json` {c_req_f3}. Unlock draft: `p5_s{nn}/minimum_usability_gate.unlock.DRAFT.json` {c_unl_f3}, seed 06\'s draft form with the seed changed {c_unl06}.')
L.append(f'The F3 entry refuses to open without this seed\'s production RANK and B10 bound to its seed, checkpoint, formal ledger, cache and window set; both bound receipts are the real CL807 receipts of this seed. {ids.get("RANK", "")}{ids.get("B10", "")}{ev["inputs"]}')
L.append(f'Decision after F3 (carried from seed 06): verify the same-descriptor target digest, matched support and both formal comparisons. {c_dec06}')
L.append(f'Both mean and upper endpoint must be strictly negative for each computable comparison. {c_dec06}{c_cond1}')
L.append('')
L.append('## Section registered scoring — purpose scoring')
L.append('')
L.append(f'Reviewed score invocation template (release fields in angle brackets; bwrap view per the owner ruling of 2026-12-07): {c_rul}')
L.append('')
L.append('```sh')
L.append(f'PYTHONPATH={PATHS} bwrap --tmpfs / <every top-level entry of / bound at its own path: directories --bind, /dev --dev-bind, /proc --bind, symlinks recreated> \\')
for f in ('decision.json', 'investigation.json', 'owner.json'):
    L.append(f'  --ro-bind {ROOT}/pair_01/disposition/{f} {CONT}/{f} \\')
L.append(f'  {PY} -B {ROOT}/score_mask_01/scoring_entries.py score <final-request-path> <final-request-sha256>')
L.append('```')
L.append('')
L.append(f'Request draft: `p5_s{nn}/SCORING_REQUEST_DRAFT.json` {c_req_sc}. Unlock draft: `p5_s{nn}/scoring.unlock.DRAFT.json` {c_unl_sc}.')
L.append(f'The packing comparison of this seed has status investigate with a settled/include disposition, so the entry requires a decision reference; the request names the decision at its original path and the view maps the three byte-identical copies read-only there, nothing else remapped or hidden. {ids["decision"]}{ids["disp_investigation.json"]}{ids["disp_owner.json"]}{c_rul}')
L.append(f'Scoring code, check scripts and decision files are unchanged; the full rehearsal command line and the bwrap version are in the scoring read. {ids["mask_scoring_entries.py"]}{ev["bwrapv"]}{c_score}')
L.append(f'Conditions for scoring: {c_disp}')
L.append(f'1. Scoring starts after the F3 log transaction has reconciled and the F3 receipt passes; the plan\'s pass rule is each comparison\'s mean and two-sided 95% upper endpoint strictly below zero, and the entry refuses to score on an F3 receipt that has not passed. {c_cond1}')
L.append(f'2. The final scoring request differs from the signed draft in the F3 receipt reference and the release fields, and in nothing else. {c_cond2}')
L.append(f'3. A failed or uncomputable F3, an ambiguous reserved exit, or an unreconciled log returns to the owner, and scoring does not start. {c_cond3}')
L.append('')
L.append('## Static bindings')
L.append('')
L.append(f'The full digest for each field is the literal SHA-256 or matched digest in its numbered claim below; the side-by-side attachment repeats every locator and full digest beside its source and the 06 counterpart: `p5_s{nn}/RECONCILIATION_CL1001_S{nn}_{rev}.md` [RECON].')
L.append('')
L.append('| Field | Exact locator | Full SHA-256 evidence |')
L.append('|---|---|---|')
L.append(f'| Dispatch | `{DISPATCH}` | {c_disp} |')
L.append(f'| Owner rulings in chat (bwrap view) | `{TASKREL}/records/OWNER_RULINGS_IN_CHAT_20261207.txt` | {c_rul} |')
L.append(f'| Seed 06 F3 sheet (base) | `{FR06}/UNSIGNED_CL812_S06_MINIMUM_USABILITY_GATE_r2.md` | {c_f3sheet} |')
L.append(f'| Seed 06 scoring preparation (base) | `{FR06}/records/scoring_preparation/UNSIGNED_SCORING_PREPARATION_r3.md` | {c_prep} |')
L.append(f'| WALK r3 | `{FR06}/WALK_CL812_S06_DEV_r3.md` | {c_walk} |')
L.append(f'| EVIDENCE r3 | `{FR06}/EVIDENCE_CL812_S06_DEV_r3.md` | {c_evid} |')
L.append(f'| Accepted pre-read handoff | `{FR06}/HANDOFF_CL812_S06_PRE_READ_CLOSURE_r2.md` | {c_hand} |')
L.append(f'| F3 unlock draft (PC; unsigned) | `{TASKREL}/p5_s{nn}/minimum_usability_gate.unlock.DRAFT.json` | {c_unl_f3} |')
L.append(f'| Scoring unlock draft (PC; unsigned) | `{TASKREL}/p5_s{nn}/scoring.unlock.DRAFT.json` | {c_unl_sc} |')
L.append(f'| F3 request draft | `{TASKREL}/p5_s{nn}/F3_REQUEST_DRAFT.json` | {c_req_f3} |')
L.append(f'| Scoring request draft | `{TASKREL}/p5_s{nn}/SCORING_REQUEST_DRAFT.json` | {c_req_sc} |')
L.append(f'| Request diff against 06 | `{TASKREL}/p5_s{nn}/P5_REQUESTS_DIFF_vs_06.txt` | {c_req_diff} |')
L.append(f'| Bundle diff against 06 (P1) | `{TASKREL}/records/bundle_s{nn}/P1_DIFF_vs_06.diff` | {c_p1diff} |')
L.append(f'| Deploy receipt (every member verified at 241) | `{TASKREL}/records/SEND_deploy_s{nn}_01.json` | {c_deploy} |')
for field, loc, tag, *_ in rows:
    L.append(f'| {field} | `{loc}` | {tag} |')
L.append('')
L.append('## Release-time fields — blank for owner review')
L.append('')
L.append(f'F3 section: final real request path and SHA-256: ____ . Signed purpose-specific unlock path and SHA-256: ____ . Distinct fresh primary and backup paths: ____ / ____ . Named PC log custodian: ____ . Exclusive interval and sole launch owner: ____ . Current PC log base SHA-256: ____ . Verified dedicated 241 copy path and SHA-256: ____ . Actual reservation identity and purpose/request/formal-ledger binding: ____ . Owner decision, signature and time: ____ . {c_f3sheet}')
L.append(f'Scoring section: reconciled real F3 receipt path and SHA-256: ____ . Final real request path and SHA-256: ____ . Signed purpose-specific unlock path and SHA-256: ____ . Distinct fresh primary and backup paths: ____ / ____ . Named PC log custodian: ____ . Exclusive interval and sole launch owner: ____ . Current PC log base SHA-256: ____ . Verified dedicated 241 copy path and SHA-256: ____ . Actual reservation identity and purpose/request/formal-ledger binding: ____ . Owner decision, signature and time: ____ . {c_prep}{c_cond2}')
L.append('')
L.append(f'The one-use rule below is seed 06\'s F3 sheet line 70, word for word; it applies to each section\'s transaction. {c_l70}')
L.append('')
L.append(ONE_USE)
L.append('')
L.append('## Rehearsal on synthetic targets (P4, this seed root)')
L.append('')
L.append(f'Paired inputs verified at the receiver and the production RANK and B10 fields checked against the seed binding. {ev["inputs"]}{c_chain}')
L.append(f'Production A1 computed without opening any H5; its matched identities equal seed 06\'s. {ids["a1"]}{ev["a1"]}')
L.append(f'In production mode the bundle refused seed 06\'s formal ledger. {ev["mf06"]}{ev["a1"]}')
L.append(f'Synthetic F3 passed with primary equal to backup. {ev["f3pass"]}{ev["f3pb"]}')
L.append(f'The three must-fail cases (seed 06 RANK with this formal ledger, F3 with passed=false, seed 06 certificate INDEX) were refused with the log unchanged and no output. {ev_mf}')
L.append(f'Scoring in the bwrap view: write order, read counts and coverage of 2915 windows per ledger, score and radii receipts, primary equal to backup. {ev["order"]}{ev["counts"]}{ev["cover"]}{ev["pb"]}{ev["rehearsal"]}')
L.append(f'The disposition copies kept their digests after the run and /tmp3 is still absent on the host. {ev["dafter"]}{ev["host"]}{ev["scoredone"]}')
L.append('')
c_rul2 = C('rulings2', 'sha', f'{TASKREL}/records/OWNER_RULINGS_IN_CHAT_20261207_02.txt')
L.append('## Rulings record')
L.append('')
L.append(f'The bwrap ruling bound above stays in force {c_rul}.')
L.append(f'The second rulings record of 12-07 holds a later and separate ruling, the handover of the Delta_WF lock release {c_rul2}.')
L.append('SUPERSEDED-OK OWNER_RULINGS_IN_CHAT_20261207.txt the newer sibling _02 records a separate later ruling and leaves the bwrap ruling in force')
L.append('')
TAILTAG = re.compile(r'\.\s+((?:\[C\d+\])+)$')
L = [line if line == ONE_USE else TAILTAG.sub(r' \1.', line) for line in L]

# ---- reconciliation attachment (written first; its digest is bound by a sha claim in the document)
R = [f'# Seed {seed} · F3 and scoring static binding reconciliation', '',
     f'Scope: dev / minimum_usability_gate and scoring / 241. Unix paths are on 241 except the checkpoint and decision locators on 142. Sources are relative to the task-5 workspace. Built from `exec/make_p5_doc.py`.', '',
     '| Field | Exact path / locator | Full SHA-256 | Source receipt / file | Qualification | Seed 06 counterpart |', '|---|---|---|---|---|---|']
for field, loc, tag, src, qual, s06 in rows:
    cl = claims[int(tag[2:-1]) - 1].split(' | ')
    full = cl[3] if cl[1] == 'sha' else cl[3].split(' ', 1)[1].split()[-1]
    R.append(f'| {field} | `{loc}` | `{full}` | `{src}` | {qual} | {s06} |')
rec_name = f'RECONCILIATION_CL1001_S{nn}_{rev}.md'
with (P5 / rec_name).open('x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(R) + '\n')
rec_rel = f'{TASKREL}/p5_s{nn}/{rec_name}'
c_rec = f'C{len(claims) + 1:02d}'
claims.append(f'{c_rec} | sha | {rec_rel} | {fsha(rec_rel)}')
text = '\n'.join(L).replace('[RECON]', f'[{c_rec}]') + '\n\n```claims\n' + '\n'.join(claims) + '\n```\n'
doc_name = f'UNSIGNED_CL1001_S{nn}_F3_AND_SCORING_{rev}.md'
with (P5 / doc_name).open('x', encoding='utf-8', newline='\n') as f:
    f.write(text)
for n in (rec_name, doc_name):
    print(n, hashlib.sha256((P5 / n).read_bytes()).hexdigest())
